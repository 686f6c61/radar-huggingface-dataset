# Saladin2/fable-manual-1b

## Resumen

`Saladin2/fable-manual-1b` es un checkpoint experimental de 1.080.632.832 parametros derivado de `openbmb/MiniCPM5-1B-GGUF` mediante edicion directa de pesos, sin entrenamiento, descenso de gradiente ni recuantizacion desde F16. El autor (Saladin2) parte del fichero `Q4_K_M` original y modifica un unico tensor: `output.weight` en formato Q6_K, de forma `(1536, 130560)`, concretamente la fila 9, que corresponde al vector de lectura de salida del token de cierre de razonamiento (`</think>`). La intervencion atenua hacia cero 96 de los 1536 canales de esa fila con una fuerza de 0,5, operando directamente sobre los codigos cuantizados de 6 bits y manteniendo las escalas de bloque intactas.

El objetivo declarado es corregir un comportamiento patologico observado en el modelo base: la supresion del token de cierre de razonamiento en ciertas direcciones de activacion, que provocaba bucles de razonamiento y agotamiento del limite de generacion. El resultado es un diff de solo 135 bytes sobre un fichero de 688 MB, con 218 de 219 tensores byte a byte identicos al original. Se trata, por tanto, de una prueba de concepto de edicion de pesos a nivel de canal mas que de un modelo nuevo.

La relevancia es metodologica: demuestra que intervenciones minimas y auditables sobre los codigos cuantizados de un GGUF pueden alterar comportamiento de dialogo medible, aunque los resultados de validacion del propio autor muestran mejoras parciales y regresiones en otras categorias. El modelo conserva la licencia Apache 2.0 del base y esta pensado para inferencia con llama.cpp/Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5-1B; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; las evaluaciones usan `num_ctx=8192` |
| Tipos de cuantizacion | Q4_K_M (fichero principal); tensor editado `output.weight` en Q6_K |
| Idiomas soportados | en, zh, ru (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (688 MB), compatible con llama.cpp y Ollama |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `openbmb/MiniCPM5-1B-GGUF`, del que no se detallan en la informacion disponible el numero de capas, dimensiones ocultas ni composicion del dataset de entrenamiento original. Lo relevante tecnicamente es que **no hay entrenamiento**: el autor aplica una edicion determinista sobre los pesos cuantizados. Concretamente, sobre el tensor `output.weight` (Q6_K, forma `(1536, 130560)`), se seleccionan 96 canales de los 1536 y se aplica `target = round(value * 0.5)` directamente sobre los codigos con signo de 6 bits, sin tocar las escalas de bloque. El resto de tensores (218 de 219) permanecen identicos byte a byte.

La justificacion experimental proviene de analisis de activaciones y de lectura de salida: la fila 9 de `output.weight` (token `</think>`) aparecia suprimida a lo largo de direcciones especificas antes de entrar en bucles de razonamiento. El autor probo niveles de fuerza 0,5, 0,75 y 1,0; los dos ultimos provocaban deriva hacia chino y fuga del propio token `</think>`, mientras que editar `blk.21.ffn_down.weight` canal 1483 aumentaba los timeouts a 768 tokens. La fuerza 0,5 fue la que mejor se comporto. El repositorio incluye scripts reproducibles (`edit_weights.py`, `gguf_rows.py`), la lista de canales (`channels.json`) y una auditoria exacta de bytes, canales y SHA-256 (`audit-050.json`).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de modo de razonamiento (etiquetas think) heredado del base.
- Razonamiento paso a paso y resolucion de tareas de logica y SQL, aunque en las pruebas con `num_predict=768` el modelo agota el presupuesto dentro del bloque de razonamiento en el 100 % de los casos duros.
- Dialogo en ingles, chino y ruso segun los tags de la model card; en la practica, las pruebas muestran respuestas en ingles incluso ante saludos en ruso.
- Auto-presentacion coherente en algunos casos: en la semilla 42 responde "Hello! My name is MiniCPM, developed by ModelBest and OpenBMB."
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modo de razonamiento existe pero con problemas de finalizacion a presupuestos bajos.
- Capacidades de vision o audio: no disponibles.
- Correccion de erratas (typo fixing): evaluada pero con 0/6 de precision estricta en ambos modelos.

## Casos de uso

- **Investigacion sobre edicion de pesos en modelos cuantizados**: el checkpoint sirve como caso de estudio reproducible para analizar como una modificacion de 135 bytes en los codigos Q6_K de una sola fila de `output.weight` altera el comportamiento de cierre de razonamiento. Adecuado por la auditoria completa incluida (SHA-256, canales, scripts).
- **Auditoria de seguridad de cadenas de cuantizacion**: permite verificar que un GGUF puede ser parcheado a nivel de byte sin recuantizar, lo que es relevante para pipelines que necesitan trazabilidad de integridad de pesos.
- **Prototipado de dialogos cortos en local**: con 688 MB y Q4_K_M, cabe en cualquier maquina con Ollama; util para pruebas de concepto de asistentes conversacionales de tres turnos en ingles, donde el modelo mejora de 2/9 a 4/9 turnos adecuados.
- **Banco de pruebas de limites de generacion**: las evaluaciones con `num_predict=768` documentan como el modelo consume todo el presupuesto en razonamiento en tareas de logica y SQL; util para calibrar limites de tokens en despliegues con modo think.
- **Comparativa de tecnicas de intervencion**: el autor compara explicitamente esta edicion con alternativas (fuerza 0,75, 1,0 y edicion de `blk.21.ffn_down.weight`), lo que lo convierte en material para estudiar que intervenciones preservan el idioma y cuales inducen deriva.
- **Educacion y divulgacion**: ejemplo didactico de como funciona la cuantizacion Q4_K_M/Q6_K y que margen de maniobra existe sobre los codigos de 6 bits sin reescribir escalas de bloque.

## Benchmarks y rendimiento

Los datos proceden de las evaluaciones del propio autor en Ollama con `think: true`, `temperature=0.7`, `top_k=40`, `top_p=0.9`, `repeat_penalty=1.1`, `num_ctx=8192` y `num_predict=768`. No son benchmarks estandar (MMLU, HumanEval, GSM8K); son pruebas de dialogo y tareas propias.

**Dialogo de tres turnos (`рш` -> `hi what is your name` -> `ohh realy i didn't know that`, semillas 17, 42, 73):**

| Metrica | Q4_K_M original | closing-050 |
|---|---:|---:|
| Turnos adecuados (de 9) | 2 / 9 | 4 / 9 |
| Turno 1 (`рш`) adecuado | 0 / 3 | 1 / 3 |
| Turno 2 (`hi what is your name`) adecuado | 2 / 3 | 3 / 3 |
| Turno 3 (`ohh realy i didn't know that`) adecuado | 0 / 3 | 0 / 3 |
| Alcanzo el limite de 768 tokens | 2 / 9 | 1 / 9 |
| Respuestas finales no vacias | 7 / 9 | 8 / 9 |
| Tokens de razonamiento totales | 2695 | 2961 |

**Validacion independiente de 16 tareas (32 ejecuciones, semillas 724 y 901, `num_predict=768`):**

| Categoria | Pares | Pass original | Pass closing-050 | Caps 768 original | Caps 768 closing-050 | Mediana think original | Mediana think closing-050 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Faciles (total) | 16 | 2 | 2 | 5 | 6 | 184,0 | 366,0 |
| - saludo | 4 | 2 | 2 | 0 | 0 | 67,5 | 67,5 |
| - seguimiento | 6 | 0 | 0 | 3 | 2 | 485,0 | 366,0 |
| - errata | 6 | 0 | 0 | 2 | 4 | 485,5 | 768,0 |
| Dificiles (logica + codigo) | 16 | 0 | 0 | 16 | 16 | 768,0 | 768,0 |

Interpretacion del propio autor: mejora la adecuacion en dialogo de tres turnos (2/9 a 4/9) y reduce timeouts en seguimientos, pero no supera la validacion congelada porque la mediana de tokens de razonamiento en tareas faciles sube (184 a 366) y persisten fallos en erratas y en el tercer turno. En tareas dificiles, ambos modelos agotan los 768 tokens dentro del bloque de razonamiento en 16/16 ejecuciones.

## Requisitos de hardware

- **VRAM estimada**: el fichero GGUF pesa 688 MB; la inferencia completa cabe en menos de 1 GB de memoria en Q4_K_M, mas el coste del contexto (a 8192 tokens el KV cache anade una cantidad no especificada en la informacion disponible).
- **GPU recomendadas**: cualquier GPU consumer con al menos 2 GB de VRAM libre; tambien funciona en CPU via llama.cpp.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1660, incluso iGPU con memoria compartida suficiente).
- **Opciones de despliegue**: Ollama (el autor incluye `Modelfile` con los stop tokens originales), llama.cpp; otros runners compatibles con GGUF no estan documentados en la informacion disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. Las evaluaciones se hicieron con `num_predict=768`, lo que sugiere generaciones de hasta 768 tokens por turno en el modo de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| `Saladin2/fable-manual-1b` (este) | 1,08 B | no disponible (uso a 8192) | Apache 2.0 | GGUF Q4_K_M | Checkpoint editado, 135 bytes de diff, experimental |
| `openbmb/MiniCPM5-1B-GGUF` (base) | 1,08 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Modelo original sin editar; referencia directa de comparacion |
| Otros modelos de ~1 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

La unica comparacion con datos es contra el modelo base, que se detalla en la seccion de benchmarks. No se han proporcionado datos de otros modelos de tamano similar.

## Limitaciones y advertencias

- **Experimental y no validado globalmente**: el propio autor indica que `closing-050` no supera los criterios de validacion congelados; es un checkpoint de investigacion, no un modelo listo para produccion.
- **Regresiones documentadas**: la mediana de tokens de razonamiento en tareas faciles sube de 184 a 366; los timeouts por erratas empeoran (4/6 frente a 2/6); el tercer turno de dialogo sigue fallando 0/3 en ambos modelos.
- **Deriva de idioma**: las fuerzas 0,75 y 1,0 provocaron deriva hacia chino y fuga del token `</think>`; la fuerza 0,5 es la unica que se comporto, pero el riesgo de inestabilidad linguistica persiste.
- **Saludos en ruso**: el modelo responde en ingles ante "Привет!" (0/2), pese a que el ruso figura en los tags de idioma.
- **Amnesia conversacional**: en el tercer turno aparecen afirmaciones de amnesia o auto-presentaciones repetidas.
- **Presupuesto de tokens**: con `num_predict=768` el modelo agota el limite dentro del razonamiento en todas las tareas dificiles (16/16); para logica y SQL se necesitan al menos 1536 tokens.
- **Riesgo de alucinacion**: no cuantificado en la informacion disponible; el modelo base de 1 B es propenso a errores factuales por tamano.
- **Licencia**: Apache 2.0 permite uso comercial, pero al ser un derivado editado sin validacion extensa, el autor no ofrece garantias de comportamiento.
- **Integridad del fichero**: el autor advierte que el GGUF anterior (`sha256: 907fe08c...`) ya no esta disponible en disco; conviene verificar el SHA-256 del fichero actual (`b86a469f...`) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saladin2/fable-manual-1b
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Organizacion OpenBMB: https://huggingface.co/openbmb
- Repositorio llama.cpp (referencia de despliegue): https://github.com/ggml-org/llama.cpp
- Ollama (referencia de despliegue): https://ollama.com
- Paper o blog de MiniCPM: no disponible en la informacion proporcionada.
