# Xylolabs/Qwen3-VL-2B-Vision-DX-M1

## Resumen

Qwen3-VL-2B-Vision-DX-M1 es una compilación en grafos DXNN de precisión INT8 del vision tower del modelo Qwen/Qwen3-VL-2B-Instruct, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo generativo completo: es un encoder de características de imagen que sustituye el bloque de visión del VLM original y produce los tokens de imagen y las tres características DeepStack que el decoder de texto consume.

El paquete está pensado para despliegues en el borde (edge) con aceleración NPU: las capas lineales se ejecutan en la NPU DX-M1 y el host se encarga de LayerNorm, RoPE, atención y GELU. El decoder de texto correspondiente se distribuye por separado en Xylolabs/Qwen3-VL-2B-DEEPX. La relevancia actual radica en que permite integrar un encoder de visión de 2B parámetros en hardware de bajo consumo con cuantización INT8, algo poco habitual en el ecosistema de VLMs open source.

El repositorio ocupa 1,2 GB y se publica bajo licencia Apache 2.0, heredada del modelo base. La entrada está restringida a imágenes de 448 x 448 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (tower de visión de Qwen3-VL-2B-Instruct), compilado a grafos DXNN INT8 |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct); parámetros del vision tower no disponibles por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de imagen; produce 196 tokens por imagen de 448 x 448) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (pack + graphs) para runtime dx-open-runtime; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 del vision tower del VLM Qwen3-VL-2B-Instruct, compilada en 105 grafos DXNN para la NPU DEEPX DX-M1. La partición de cómputo es híbrida: la NPU ejecuta las capas lineales y el host ejecuta LayerNorm, RoPE, atención y GELU. La salida son cuatro bloques float32 de 196 x 2048: los tokens de imagen y las tres características DeepStack (niveles 1, 2 y 3) que el decoder de texto del VLM original utiliza para fusionar información visual multi-escala.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base Qwen3-VL-2B-Instruct y no se detallan en la model card de esta compilación. La innovación técnica destacable es la propia cadena de compilación INT8 a DXNN con particionado NPU/host y la preservación de las características DeepStack con alta fidelidad numérica (coseno medio de 0,9939 en los tokens de imagen y 0,9997 / 0,9967 / 0,9958 en DeepStack 1-3 frente a PyTorch float64).

## Capacidades

- Extracción de características de imagen: genera 196 tokens de 2048 dimensiones por imagen de 448 x 448.
- Producción de características DeepStack (tres niveles) para fusión multi-escala en el decoder de texto.
- Ejecución de capas lineales en NPU DX-M1 con cuantización INT8.
- Integración con el decoder Qwen3-VL-2B-DEEPX para completar un pipeline VLM en edge.
- No incluye generación de texto, razonamiento, tool calling ni capacidades de agente por sí mismo: esas funciones residen en el decoder de texto separado.
- No soporta actualmente entrada de imagen en `dx_open_vlm`; el tower funciona como encoder independiente.
- Solo admite entradas de 448 x 448 píxeles.

## Casos de uso

- Clasificación y búsqueda visual en el borde: el encoder genera embeddings de 196 x 2048 que pueden indexarse en una base vectorial para búsqueda por similitud de imágenes en dispositivos con NPU DX-M1, sin depender de la nube.
- Preprocesado de visión para pipelines VLM en edge: combinado con Qwen3-VL-2B-DEEPX, permite ejecutar un VLM completo en hardware de bajo consumo para tareas de descripción de imágenes o respuesta a preguntas visuales.
- Inspección industrial en línea de producción: al ejecutarse sobre NPU con 408,5 MB de memoria de dispositivo, el encoder puede alimentar un clasificador o un decoder de texto para detectar defectos en imágenes de 448 x 448 a ritmo de ~2,24 s por imagen en el hardware de referencia.
- Sistemas de videovigilancia con análisis semántico: los tokens de imagen y las características DeepStack permiten alimentar un decoder que describa escenas o detecte eventos, ejecutándose localmente sin enviar vídeo a servidores externos.
- Automatización de inventario y logística: extracción de características de fotos de productos para emparejamiento visual y control de stock en dispositivos empotrados.
- Asistencia a personas con discapacidad visual: pipeline local de captura de imagen y descripción mediante el decoder asociado, con latencia controlada y sin conexión a internet.
- Prototipado de investigación en VLMs cuantizados: banco de pruebas para estudiar el impacto de la cuantización INT8 en las características DeepStack y en la calidad de la fusión multimodal.

## Benchmarks y rendimiento

Datos publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y `dxm1-open 3.1.0`, con imágenes de 448 x 448, mediana de 80 codificaciones (8 imágenes de COCO val2017, 10 cada una), comparado con PyTorch float64:

| Metrica | Valor |
|---|---|
| Tiempo de codificacion (1 imagen) | 2,24 s |
| Tiempo de firmware NPU | 0,205 s (1.336 llamadas) |
| Memoria de dispositivo | 408,5 MB (105 grafos) |
| Memoria de host (outliers) | 808 MB |
| Coseno medio (196 tokens) | 0,9939 |
| Coseno DeepStack 1-3 | 0,9997 / 0,9967 / 0,9958 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un encoder de visión y no de un modelo generativo.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4) con firmware 2.7.6 o superior y driver `dxm1-open` 3.1.0.
- Memoria de dispositivo: 408,5 MB para los 105 grafos DXNN.
- Memoria de host: 808 MB para los outliers.
- CPU host: el benchmark se midió con un Ryzen 5 9600X; se requiere Linux con soporte para compilación C++20 y OpenMP.
- No cabe en GPU consumer: el formato DXNN es específico de la NPU DX-M1 y no se ejecuta en CUDA, ROCm ni CPU genérica.
- Despliegue: runtime `dx-open-runtime` (rama `cpp-runtime-3.2.2`), compilando `src/vit.cpp`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,24 s por imagen de extremo a extremo, de los cuales 0,205 s corresponden al firmware de la NPU; el resto es cómputo en host (atención, LayerNorm, RoPE, GELU) y transferencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Vision-DX-M1 | 2B (vision tower de Qwen3-VL-2B) | no disponible (196 tokens/imagen) | Coseno 0,9939 vs float64; 2,24 s/imagen en DX-M1 | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | Referencia float; sin cuantizar | Apache 2.0 | Hugging Face, transformers |
| Xylolabs/Qwen3-VL-2B-DEEPX | 2B (decoder de texto) | no disponible | No disponible | Apache 2.0 | Hugging Face, runtime dx-open-runtime |

La comparativa se limita al ecosistema Qwen3-VL y a la propia familia DEEPX de Xylolabs, ya que no se dispone de datos de otros encoders de visión cuantizados a INT8 para NPU DX-M1 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce características de imagen; requiere el decoder Qwen3-VL-2B-DEEPX para tareas de texto.
- Entrada restringida a 448 x 448 píxeles; no admite resoluciones dinámicas ni imágenes de mayor tamaño.
- `dx_open_vlm` no acepta todavía características de imagen, por lo que el tower debe ejecutarse como encoder independiente.
- Dependencia fuerte de hardware: solo funciona en NPU DEEPX DX-M1 con firmware y driver específicos; no hay portabilidad a GPU o CPU.
- La cuantización INT8 introduce una pérdida de fidelidad numérica (coseno 0,9939 en tokens de imagen), que puede afectar a tareas sensibles a detalles finos.
- La mayor parte del tiempo de codificación (2,24 s frente a 0,205 s de NPU) se consume en el host, lo que limita el throughput en configuraciones de CPU más lentas.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento en dominios específicos.
- Proyecto comunitario independiente: no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de dicha empresa.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Decoder de texto asociado: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DX-M1/blob/main/BENCHMARKS.md
