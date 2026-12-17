# pranavkarra/scorelens-olimpic-30b-lora

## Resumen

ScoreLens OLiMPiC 30B LoRA es un adaptador PEFT (LoRA) publicado por Pranav Karra sobre el modelo base multimodal Muse-Glimmer-30B, de 30.000 millones de parametros. Su tarea concreta es el reconocimiento optico de musica (OMR): recibe una imagen recortada de un sistema de piano (dos pentagramas) y devuelve Linearized MusicXML (LMX), una representacion textual que describe voces, duraciones y tiempos suficientes para reconstruir ambos pentagramas.

El adaptador se entrena exclusivamente con imagenes sinteticas del corpus OLiMPiC (7.500 sistemas de piano sinteticos y 160 de desarrollo), generadas a partir de transcripciones de OpenScore Lieder. Se trata de un ajuste supervisado con LoRA de rango 64 en BF16 sobre las proyecciones de atencion y MLP del lenguaje y sobre el conector de vision, con alpha 128, dropout 0,05, perdida solo en la parte de completado y longitud maxima de 4.096 tokens. El checkpoint final es el paso 469, con 385.253.376 parametros en 734 tensores.

Su relevancia radica en que es una receta reproducible y abierta (Apache 2.0) para OMR con un VLM de 30B, con dataset, script de reproduccion y evaluacion emparejada publicados. No sustituye a un sistema de transcripcion musical de produccion: el propio autor advierte de que el modelo puede equivocarse en el ritmo, repetir un compas o detenerse antes de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer multimodal (modelo base Muse-Glimmer-30B) con adaptador LoRA sobre atencion, MLP y conector de vision |
| Parametros totales | 30B en el modelo base; adaptador LoRA de 385.253.376 parametros en 734 tensores |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); no se documenta la ventana nativa del base |
| Tipos de cuantizacion | no disponible (el adaptador se publica en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la salida es MusicXML, no texto natural) |
| Licencia | Apache 2.0 (adaptador); el modelo base tiene licencia y politica de uso propias |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,8 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse-Glimmer-30B, un modelo multimodal de tipo image-text-to-text de 30B parametros. El LoRA es de rango 64 en BF16, con alpha 128 y dropout 0,05, aplicado a las proyecciones de atencion y MLP del modulo de lenguaje y al conector de vision. La perdida se calcula solo sobre la completacion (completion-only loss), con longitud maxima de 4.096 tokens.

El entrenamiento usa el framework White Circle Halo 1.3.1 sin modificar, en una unica B200 de Modal, semilla 42, una epoca, batch 4 con 4 microbatches por actualizacion y schedule coseno con learning rate pico de 0,0001. El conjunto de datos son 7.500 sistemas de piano sinteticos y 160 sistemas reservados para desarrollo, derivados de OLiMPiC con transformaciones de imagen publicadas bajo CC BY-SA 4.0 y transcripciones subyacentes de OpenScore Lieder en CC0. El adaptador se inicia desde cero, sin cargar pesos, escaneos de entrenamiento ni ejemplos GrandStaff del estudio original. El checkpoint publicado es el final del paso 469, sin seleccion basada en test. El SHA-256 del fichero de tensores es `5ce3ac1fc6c71fd4667fb296b5df124c9e618d367ad1f85cb1d85c683e175fed`.

## Capacidades

- Reconocimiento optico de musica: convierte una imagen recortada de un sistema de piano en Linearized MusicXML (LMX) con voces, duraciones y tiempos.
- Reconstruccion de dos pentagramas a partir de una sola imagen del sistema.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) con prompts de tipo zero-shot LMX.
- Soporte de plantilla de razonamiento con control de esfuerzo ("reasoning-effort template") de Halo Muse Glimmer.
- Generacion de hasta 1.536 tokens por sistema en la evaluacion emparejada (decodificacion greedy).
- No se documentan capacidades de tool calling, agentes, matemáticas, codigo ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de partituras escaneadas de piano: el modelo recibe un recorte de sistema y devuelve LMX que puede convertirse a MusicXML para edicion en MuseScore o similar; es adecuado porque la salida ya incluye voces y duraciones de ambos pentagramas.
- Construccion de corpus musical etiquetado: procesar lotes de imagenes sinteticas o escaneadas para generar transcripciones candidatas que luego se revisan; el dataset sintetico de entrenamiento permite generar volumen a bajo coste.
- Evaluacion comparativa de sistemas OMR: usar el adaptador como baseline reproducible frente a otros modelos, con el scorer publicado que compara tono, onset y duracion tras fusionar ligaduras.
- Investigacion en adaptacion de VLMs a dominios especializados: la receta LoRA (rango 64, alpha 128, completion-only loss) y el script `sightread/reproduce.sh` sirven de plantilla para otros dominios de imagen-a-estructura.
- Asistencia a musicologos en transcripcion de lieder: el modelo puede proponer una transcripcion inicial de sistemas de piano de OpenScore Lieder que el experto corrige, reduciendo el trabajo manual de introduccion.
- Prototipado de herramientas de lectura a primera vista: integrar el modelo en un pipeline que muestre la partitura y su LMX asociado para entrenamiento o validacion de lectores musicales.
- Verificacion de calidad de escaneos: detectar sistemas mal recortados o ilegibles porque el modelo produce salidas truncadas o incoherentes que sirven de senal de alerta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un scorer emparejado que compara tono, onset y duracion tras fusionar ligaduras, con tres demostraciones para el base y decodificacion greedy de hasta 1.536 tokens por sistema, pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 0,8 GB en disco, pero el modelo base de 30B requiere cargar sus pesos completos; en BF16 serian del orden de 60 GB y en cuantizacion de 4 bits del orden de 16-18 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200. Para inferencia se recomienda A100 80 GB, H100 80 GB o B200; no se documentan pruebas en GPUs de consumo.
- Cabe en GPU de consumo: no disponible; no hay evidencia publicada de ejecucion en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: el adaptador es PEFT y se carga sobre Muse-Glimmer-30B; la model card indica usar la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.1` y el comando `SEED=42 bash sightread/reproduce.sh pranavkarra/scorelens-olimpic-30b-lora`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScoreLens OLiMPiC 30B LoRA | 30B base + 385M adaptador | 4.096 tokens de entrenamiento | OMR imagen a LMX | Apache 2.0 (adaptador) | Hugging Face, 40 descargas |
| ScoreLens sightread-glimmer-30b-lora (estudio original) | 30B base + adaptador LoRA | no disponible | OMR imagen a LMX | no disponible en la informacion | Hugging Face |
| Muse-Glimmer-30B (modelo base) | 30B | no disponible | image-text-to-text general | licencia propia del base | Hugging Face |

El adaptador OLiMPiC se diferencia del estudio original en que parte de cero y usa solo imagenes sinteticas OLiMPiC, sin cargar pesos ni ejemplos GrandStaff; sus resultados son independientes de los reportados para el checkpoint original. Frente al modelo base, el adaptador especializa la salida hacia LMX para sistemas de piano.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede leer mal el ritmo, repetir un compas o detenerse antes de tiempo; toda transcripcion debe verificarse contra la partitura.
- Entrenado solo con imagenes sinteticas de OLiMPiC; el rendimiento en escaneos reales con ruido, rotaciones o iluminacion variable no esta documentado.
- La evaluacion emparejada no se ha publicado con cifras en la informacion disponible; no hay evidencia cuantitativa de calidad.
- La longitud de contexto de entrenamiento es de 4.096 tokens y la decodificacion de evaluacion se limita a 1.536 tokens por sistema, lo que puede truncar sistemas densos.
- El adaptador tiene licencia Apache 2.0, pero el modelo base Muse-Glimmer-30B tiene su propia licencia y politica de uso que deben respetarse.
- Los datos de entrenamiento derivan de OLiMPiC (CC BY-SA 4.0) y OpenScore Lieder (CC0); las obligaciones de atribucion de CC BY-SA 4.0 aplican a las transformaciones publicadas.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio de partituras de piano.
- Riesgo de alucinacion en la notacion generada: el modelo puede inventar notas o duraciones plausibles pero incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavkarra/scorelens-olimpic-30b-lora
- Writeup del proyecto: https://huggingface.co/spaces/pranavkarra/sightread-glimmer-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/pranavkarra/scorelens-olimpic-synthetic/tree/335e403390a284c6c5e9d0814b9158a2a2e6aaa8
- Modelo base Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Estudio original (sightread-glimmer-30b-lora): https://huggingface.co/pranavkarra/sightread-glimmer-30b-lora
- OLiMPiC (ICDAR 2024): https://github.com/ufal/olimpic-icdar24#licenses
- OpenScore Lieder: https://fourscoreandmore.org/openscore/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Web del autor: https://pranavkarra.me/
