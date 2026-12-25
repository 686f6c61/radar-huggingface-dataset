# zzzmahesh/SmolLM3-3B-WSP-Coding-v28

## Resumen

SmolLM3-3B-WSP-Coding-v28 es un checkpoint experimental derivado de HuggingFaceTB/SmolLM3-3B, publicado por el usuario zzzmahesh en Hugging Face. No es un fine-tuning convencional: es un caso de weight-space programming (edicion directa de pesos) en el que se sustituye un unico tensor, `model.layers.35.mlp.down_proj.weight`, de la proyeccion final del MLP de la capa 35, manteniendo congelado el resto del modelo. El objetivo declarado es corregir de forma acotada el comportamiento del modelo en una tarea de programacion estructurada: seleccionar un fichero entre tres, generar dos expresiones `return` y elegir un parche entre tres opciones tras cada fallo visible.

El experimento es deliberadamente pequeno y controlado. El autor evalua ocho disenos de dominio, cada uno probado en Python y Java, con un controlador que reinicia el flujo tras errores. Los resultados pasan de 6/16 a 7/16 proyectos completos (Python 4/8 en ambas versiones; Java 2/8 a 3/8), y de 2/16 a 4/16 sin reintentos. El propio autor advierte que estos numeros no demuestran una mejora general en codigo o en comportamiento de agente, y que el p-valor no ajustado es 1.

La relevancia de este modelo reside en su valor metodologico, no en su rendimiento: documenta con hashes verificables un flujo reproducible de edicion de pesos (sustitucion verificada mediante SHA-256), cuantifica el cambio relativo de la matriz (0,455%) y aporta trazas por arm. Es material de investigacion sobre edicion de modelos y no un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B); edicion puntual en un tensor de la capa 35 del MLP |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el estudio se ejecuto en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,2 GB); tensor de reemplazo en `wsp/replacement.safetensors` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de HuggingFaceTB/SmolLM3-3B y no la modifica. El cambio se limita a un tensor: `model.layers.35.mlp.down_proj.weight`. El autor ajusta una correccion supervisada sin gradientes en esa proyeccion residual final, usando 18 operaciones en Python y Java: ocho operaciones separadas por lenguaje seleccionan entre correcciones de margen vectoriales y escalares con gaps de 1 y 4. La configuracion elegida fue `vector1`, que lleva la exactitud en tokens teacher-forced de 98 a 107 sobre 125. El cambio relativo de la matriz es del 0,455%.

No se realizo un fine-tuning clasico ni se reportan datos de entrenamiento en tokens, composicion del dataset ni fases de RLHF o DPO aplicadas a este checkpoint. El flujo de aplicacion se documenta con verificacion de integridad: hashes SHA-256 del tensor original (`d3de31d8...`) y del tensor editado (`b624b081...`), con comprobacion de dtype y forma antes de copiar el peso. El entorno de referencia usado en el estudio es Transformers 5.22.2, PyTorch 2.15.0, CPU y BF16. La revision base fijada es `fcdab600285a1a9288ed2b08a38e2499bb9cca79`.

## Capacidades

- Generacion de texto y codigo en Python y Java, evaluada de forma restringida a tareas de edicion controlada de dos ficheros.
- Seleccion de fichero entre tres candidatos en un flujo supervisado por controlador.
- Generacion de expresiones `return` con un presupuesto de 20 tokens por expresion.
- Seleccion de parches entre tres opciones con la expresion correcta incluida, tras exponer un fallo.
- Flujo iterativo con reintentos: arranque desde cero del flujo posterior a cada fallo visible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes autonomos o razonamiento multi-paso general: no disponible; el autor advierte explicitamente que los resultados no acreditan una mejora general de codigo o de comportamiento de agente.

## Casos de uso

- Investigacion en edicion de pesos (weight-space programming): el checkpoint sirve como caso reproducible para medir el efecto de modificar un unico tensor de proyeccion con hashes verificables y comparar contra el modelo base congelado.
- Validacion de pipelines de edicion de modelos: el script de sustitucion con comprobaciones SHA-256, dtype y forma puede reutilizarse como plantilla en pipelines que aplican parches de pesos sobre checkpoints abiertos.
- Estudio de deriva de comportamiento: el metrique de "control changes" (cambios en el siguiente token en prefijos no relacionados, 0/8 en este caso) permite evaluar si una edicion local afecta a capacidades no relacionadas.
- Evaluacion de robustez frente a orden de opciones: el estudio mide sensibilidad al orden de ficheros (stock 6, 8, 8; editado 7, 6, 8 con tres ordenes), util para disenar evaluaciones de seleccion en modelos pequenos.
- Banco de pruebas para modelos de 3B en codigo Python y Java: ejercicios de ocho disenos de dominio con casos, trazas por arm y comparaciones agrupadas disponibles en el repositorio.
- Base de comparacion para futuros WSP: dado que el autor documenta el ajuste `vector1` y el cambio relativo del 0,455%, sirve de linea base para reproducir o rebatir el efecto con otras configuraciones.

## Benchmarks y rendimiento

Datos proporcionados por el autor (estudio de dos ficheros con controlador; proyectos completos):

| Metrica | Stock | WSP v28 |
|---|---|---|
| Python (/8) | 4 | 4 |
| Java (/8) | 2 | 3 |
| Total (/16) | 6 | 7 |
| Sin reintentos (/16) | 2 | 4 |
| Fichero facilitado (/16) | 12 | 12 |
| Primeros modulos (/32) | 19 | 20 |
| Cambios en control (/8) | 0 | 0 |
| Orden de ficheros A (/16) | 6 | 7 |
| Orden de ficheros B (/16) | 8 | 6 |
| Orden de ficheros C (/16) | 8 | 8 |

Notas de rigor: en la ruta principal el cambio gana 2 proyectos y pierde 1; de 3 veredictos modificados, 2 se reprodujeron individualmente. El p-valor de sign-flip emparejado no ajustado es 1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,2 GB solo para pesos; el consumo real de inferencia en BF16 queda por encima, alrededor de 8-10 GB segun longitud de contexto y overhead de la cache KV (estimacion orientativa, no reportada por el autor).
- En cuantizacion de 8 bits el peso ocuparia del orden de 3,1 GB y en 4 bits del orden de 1,6 GB (estimaciones derivadas del numero de parametros; no se publican ficheros cuantizados GGUF en la informacion disponible).
- GPU: el estudio de referencia se ejecuto en CPU con BF16, lo que indica que la inferencia de un 3B es viable sin GPU. Para uso practico resultan adecuadas GPU consumer como RTX 3090 o RTX 4090 en BF16; en cuantizacion 4 bits cabe en GPU con 8 GB de VRAM (estimacion orientativa).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM.from_pretrained`) es el metodo documentado. vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, sin detalle adicional.
- Latencia y throughput: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la tarea del estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HuggingFaceTB/SmolLM3-3B | 3,08 B aprox. | no disponible | 6/16 (stock) | Apache 2.0 | Hugging Face, checkpoint base |
| zzzmahesh/SmolLM3-3B-WSP-Coding-v28 | 3.075.098.624 | no disponible | 7/16 | Apache 2.0 | Hugging Face, checkpoint completo y tensor de reemplazo |

No se dispone de datos de modelos comparables de otra familia en la informacion proporcionada; la unica comparacion documentada es contra el modelo base. El tag `base_model:finetune` enlaza directamente con SmolLM3-3B, del que difiere unicamente en el tensor `model.layers.35.mlp.down_proj.weight`.

## Limitaciones y advertencias

- El autor advierte que los resultados son exploratorios y no establecen una mejora general en programacion ni en comportamiento de agente.
- La muestra es minima (8 disenos por lenguaje, 16 proyectos); la ganancia neta en la ruta principal es de 1 proyecto (gana 2, pierde 1) y el p-valor no ajustado es 1.
- Sensibilidad al orden de opciones y al diseno de la bateria: con tres ordenes de ficheros el modelo editado rinde peor en uno de ellos (6 frente a 8 de la version stock).
- La evaluacion depende de un controlador externo que ofrece opciones y reintentos; el rendimiento sin controlador o en prompts libres no esta caracterizado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada.
- Idiomas soportados no declarados en la ficha del Hub; el estudio solo cubre Python y Java.
- Licencia Apache 2.0: uso comercial permitido por la licencia, pero los creadores originales de SmolLM3-3B no respaldan esta modificacion independiente, tal como indica el autor.
- No apto para produccion sin reevaluacion: es un artefacto de investigacion, con cero descargas y cero likes en el momento de la consulta.
- No se publican pesos cuantizados ni configuraciones de despliegue probadas mas alla de Transformers en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/SmolLM3-3B-WSP-Coding-v28
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Revision base fijada: https://huggingface.co/HuggingFaceTB/SmolLM3-3B/tree/fcdab600285a1a9288ed2b08a38e2499bb9cca79
- Datos y comparaciones agrupadas: https://huggingface.co/zzzmahesh/SmolLM3-3B-WSP-Coding-v28/blob/main/wsp.json
- Casos y trazas de prueba: https://huggingface.co/zzzmahesh/SmolLM3-3B-WSP-Coding-v28/tree/main/wsp
- Tensor de reemplazo: https://huggingface.co/zzzmahesh/SmolLM3-3B-WSP-Coding-v28/blob/main/wsp/replacement.safetensors
- Licencia: https://huggingface.co/zzzmahesh/SmolLM3-3B-WSP-Coding-v28/blob/main/LICENSE
