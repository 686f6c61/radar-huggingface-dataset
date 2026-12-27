# ScAGI/AGILLM-3-v21-700M-Reasoning-v2

## Resumen

AGILLM-3 v21 700M · Reasoning v2 es un punto de control experimental en inglés publicado por ScAGI que anade un pequeno bloque de refinamiento recurrente sobre el checkpoint original AGILLM-3 v21 700M (almacenado dentro del repositorio `ScAGI/AGILLM-3-v21-2x700M-MoE`). Su objetivo es producir respuestas aritmeticas con pasos intermedios etiquetados como think y una respuesta final, mediante inferencia autoregresiva con decodificacion voraz y entre una y cuatro pasadas de refinamiento.

El modelo se distribuye en dos formas: un archivo fusionado independiente (`agillm3-v21-reasoning-merged.pt`, 2.548.245.009 bytes) que incorpora el tokenizador y los pesos, y un adaptador LoRA (`adapter_reason700m_v2_mix25_simplex.pt`, 18.355.301 bytes) que requiere el checkpoint base fijado a una revision concreta. El formato de pesos es PyTorch personalizado, no safetensors ni GGUF, y la ejecucion de referencia esta pensada para CPU con Python 3.11 o superior.

Es relevante porque documenta de forma inusualmente honesta los limites de una mejora pequena: la evaluacion sobre 180 preguntas generadas muestra 0 aciertos con el checkpoint original, 24 con un control LoRA de una pasada y 25 con Mix25 Simplex a dos pasadas, diferencias que el propio autor califica de insuficientes para establecer una ventaja fiable. El repositorio no registra descargas ni likes, no declara licencia y el autor advierte explicitamente de que hay que verificar la aritmetica a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con bloque de refinamiento recurrente y adaptador LoRA; cabecera original SAT conservada en el fichero fusionado, con cabecera autoregresiva en el ejecutor |
| Parametros totales | 700M (aproximadamente; el fichero fusionado ocupa 2.548.245.009 bytes) |
| Parametros activos | no disponible (el checkpoint base citado pertenece a un repositorio 2x700M MoE, pero el autor indica que se usa el modelo unico de 700M almacenado en ese repositorio) |
| Longitud de contexto | 160 tokens de entrada como limite del ejecutor (prompt incluido); hasta 96 tokens nuevos por linea de comandos y 128 en la API de Python |
| Tipos de cuantizacion | no disponible (pesos en precision del checkpoint PyTorch personalizado) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch personalizado (`.pt`), no safetensors ni GGUF; adaptador LoRA separado de 18.355.301 bytes |

## Arquitectura y entrenamiento

El modelo parte del checkpoint AGILLM-3 v21 700M y le anade un bloque de refinamiento recurrente de tamano reducido, junto con ajustes de tokens de razonamiento y matrices LoRA. El ejecutor (`reasoner.py`) admite de una a cuatro pasadas de refinamiento con cache nueva por pregunta, lo que produce una respuesta de trabajo y una respuesta final. En el fichero fusionado las actualizaciones LoRA se pliegan en los pesos y se conservan los demas componentes, incluida la cabecera SAT original; la inferencia usa la cabecera autoregresiva. La decodificacion es voraz.

El entrenamiento del adaptador v2 se realizo con una GTX 1660 SUPER, semilla 702 y un presupuesto de 540 segundos por adaptador, con los mismos 180 prompts para todas las profundidades de refinamiento, mas una auditoria de chat sobre 80 prompts separada. El metodo comparado se denomina Mix25 Simplex; el control es un LoRA de una sola pasada. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La advertencia del autor es explicita: incluso una respuesta bien formateada puede contener varios errores de calculo.

## Capacidades

- Generacion de texto en ingles con orientacion a razonamiento aritmetico de enunciado y respuesta final separada.
- Cadena de razonamiento intermedia mediante etiquetas think, con pasos numericos explicitos (unidades, decenas, acarreos).
- Refinamiento iterativo configurable entre una y cuatro pasadas sobre la misma pregunta.
- Modo chat opcional para respuestas cortas de texto, mediante el fichero adicional `chat_rows.pt` y `chat.py`: coincidio en 19 de 26 nuevas formulaciones de intenciones conocidas a una pasada, con "hi" y "how are you" presentes en el entrenamiento de edicion.
- Verificacion de integridad: carga con comprobacion directa de hashes del base y del adaptador, y ficheros `SHA256SUMS` y `parity.json`.
- No se documentan capacidades de vision, audio, tool calling, function calling ni comportamiento de agentes multietapa.

## Casos de uso

- Evaluacion de tecnicas de refinamiento recurrente en modelos pequenos: el repositorio proporciona puntos de control comparables (original, control LoRA de una pasada y Mix25 Simplex) y los prompts de evaluacion, lo que permite reproducir el experimento de 180 preguntas con distintas profundidades de pasada.
- Educacion y demostracion de fallos de razonamiento aritmetico: sirve para ilustrar por que un modelo de 700M puede equivocarse en sumas y divisiones incluso con salida estructurada, comparando directamente la salida con la respuesta correcta.
- Inferencia en CPU sin GPU dedicada: el ejecutor funciona en CPU sin dispositivo CUDA (comprobaciones registradas con Python 3.12 y PyTorch 2.14.1), lo que permite integrarlo en portatiles, contenedores sin GPU o entornos educativos.
- Servicio de chat de intenciones acotadas en ingles: con el modo texto opcional y `chat_rows.pt`, el modelo puede resolver respuestas cortas de intenciones familiares, siempre que no se espere comprension conversacional general.
- Investigacion sobre adaptadores LoRA pequenos: el adaptador de 18,3 MB frente al fichero fusionado de 2,5 GB permite estudiar el coste y la portabilidad de pliegue de matrices LoRA y del bloque de refinamiento.
- Auditoria de fiabilidad y calibracion: los ficheros `evaluation.json` y `parity.json` facilitan construir procesos de validacion automatizada que comparen las pasadas uno y dos y detecten respuestas formateadas pero incorrectas.
- Prototipado de razonamiento sobre enunciados de una sola variable (multiplicacion y resta, division) con limite de 160 tokens de entrada, util como banco de pruebas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion publicada en la informacion proporcionada: 180 prompts generados, una ejecucion de entrenamiento por metodo.

| Medida | Original v21 | Control LoRA, una pasada | Mix25 Simplex, dos pasadas |
|---|---:|---:|---:|
| Respuestas finales correctas con pasos, sobre 180 | 0 | 24 | 25 |
| Correctas sin pasos (control adicional, una pasada con pesos Mix25) | no disponible | 28 (Mix25 con una pasada) | no disponible |

El propio autor senala que la diferencia de una respuesta entre los dos metodos entrenados es demasiado pequena para establecer una ventaja fiable. La auditoria de chat (80 prompts, separada) no aporta porcentajes agregados en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: es el escenario de referencia. El ejecutor funciona sin CUDA; las comprobaciones registradas se hicieron con Python 3.12 y PyTorch 2.14.1+cu132 y se lanza con `--threads 2`.
- Peso en disco: fuente fusionada de 2.548.245.009 bytes (2,6 GB de repositorio); el adaptador ocupa 18.355.301 bytes y requiere ademas el checkpoint base `original-v21.pt` de 700M.
- VRAM estimada: no disponible en la informacion proporcionada; no se publican mediciones de memoria en GPU.
- GPU recomendadas: no disponible. En el entrenamiento del adaptador se uso una GTX 1660 SUPER (presupuesto de 540 segundos), lo que indica que el ajuste es viable en hardware de consumo, pero no se detalla el hardware de inferencia.
- Opciones de despliegue: ejecucion directa con `reasoner.py` (CLI y API de Python `Model().answer(...)` / `Model.from_merged().answer(...)`) y `chat.py` para el modo texto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos personalizado impediria usarlos sin conversion.
- Productividad y latencia: no se publican cifras de tokens por segundo; el repositorio incluye un directorio `speed/` sobre tiempos y verificacion de Rattle y un video de ocho minutos, pero los valores no estan en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la evaluacion de 180 prompts | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AGILLM-3 v21 700M · Reasoning v2 (Mix25 Simplex, 2 pasadas) | 700M | 160 tokens de entrada | 25/180 correctas con pasos | no disponible | Hugging Face, 0 descargas, 0 likes |
| AGILLM-3 v21 700M · Reasoning v2 (control LoRA, 1 pasada) | 700M | 160 tokens de entrada | 24/180 correctas con pasos | no disponible | Mismo repositorio |
| AGILLM-3 v21 700M original (`original-v21.pt`) | 700M | no disponible | 0/180 correctas con pasos | no disponible | `ScAGI/AGILLM-3-v21-2x700M-MoE`, revision `c2c7664e8ba1e020c2c14146a987daea7d4edffb` |

No se dispone de comparacion con modelos externos de 700M de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de acierto muy baja: 25 de 180 respuestas finales correctas en el mejor caso documentado; el autor recomienda verificar la aritmetica manualmente.
- Salidas plausibles pero erroneas: los ejemplos registrados muestran errores en ambas operaciones de un enunciado (suma y division) con formato correcto, por lo que la apariencia de las etiquetas think no garantiza coherencia.
- Diferencia no significativa entre metodos: una respuesta de diferencia entre 24 y 25 aciertos no basta para afirmar superioridad; se trata de una unica ejecucion de entrenamiento por metodo.
- Conversacion general poco fiable segun el propio autor, pese a la coincidencia en 19 de 26 reformulaciones de intenciones conocidas.
- Solo ingles; no se documenta soporte de otros idiomas.
- Ventana muy limitada: 160 tokens de entrada incluido el prompt, maximo de 96 tokens nuevos por CLI y 128 en la API.
- Licencia no especificada: sin terminos declarados no se puede asumir uso comercial permitido.
- Formato de pesos propietario en `.pt`, con dependencia del codigo `reasoner.py` y de la revision exacta del checkpoint base; no es compatible con ecosistemas estandar de servido sin conversion.
- Repositorio sin traccion (0 descargas, 0 likes) y con enlaces a dominios externos; conviene validar la procedencia antes de integrarlo en produccion.
- El adaptador exige verificacion de hashes del base y del adaptador; desviarse de la revision fijada invalida la reproducibilidad de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v2
- Modelo base (checkpoint `original-v21.pt`): https://huggingface.co/ScAGI/AGILLM-3-v21-2x700M-MoE
- Revision fijada del base: https://huggingface.co/ScAGI/AGILLM-3-v21-2x700M-MoE/blob/c2c7664e8ba1e020c2c14146a987daea7d4edffb/checkpoints/original-v21.pt
- Demo de razonamiento: https://scagi.v6.army/reason-700m/
- Resultados y metodos: https://scagi.v6.army/reason-700m/results/
- Video (ocho minutos): https://scagi.v6.army/reason-700m/video/
- Datos de evaluacion: `./evaluation.json` en el repositorio
- Comprobaciones de paridad en CPU: `./parity.json` en el repositorio
- Modo texto de chat: `./CHAT.md` en el repositorio
- Tiempos y verificacion de Rattle: `./speed/README.md` en el repositorio
