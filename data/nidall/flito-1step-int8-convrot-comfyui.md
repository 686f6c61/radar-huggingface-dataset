# NidAll/FLiTo-1step-INT8-ConvRot-ComfyUI

## Resumen

FLiTo 1-step INT8 ConvRot para ComfyUI es una derivacion cuantizada de apple/FLiTo, un modelo de reconstruccion image-to-3D mediante gaussian splatting que genera la representacion 3D en un unico paso de inferencia. Lo publica el usuario NidAll y esta empaquetado especificamente como nodo de ComfyUI, no como modelo autonomo de Hugging Face Transformers.

El cambio principal respecto al modelo base es de eficiencia: 288 capas lineales se almacenan en INT8 con rotacion de convolucion de 256 niveles (ConvRot-256), mientras el resto de tensores quedan en BF16 y FP16. Ademas, el derivado incorpora DINOv2 ViT-L/14 (Apache-2.0) como codificador visual y el decodificador de ocupacion de TRELLIS (MIT), con tensores renombrados y constantes plegadas.

Es relevante ahora porque reduce el pico de VRAM medido a unos 1,8 GB por encima de un ComfyUI en reposo, frente a 2,9 GB de la version BF16, con un coste de calidad medido de 1,6-2,3 dB de PSNR en dos imagenes de prueba. La licencia es Apple AMLR, restringida a investigacion y sin uso comercial, y el autor no cuenta con respaldo de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo image-to-3D basado en gaussian splatting; derivado de apple/FLiTo con DINOv2 ViT-L/14 y decodificador de ocupacion TRELLIS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot-256 en 288 capas lineales; BF16 y FP16 en el resto |
| Idiomas soportados | no disponibles (pipeline de imagen a 3D, sin interfaz de texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement); solo investigacion, sin uso comercial |
| Formato de pesos | safetensors (`flito_1step_int8_convrot.safetensors`, 1,40 GB; SHA-256 `ad606924c55dd9075d2ce67040f6126c2228dd61ca28cd27f3e7f47e711b65fc`) |

## Arquitectura y entrenamiento

El modelo base apple/FLiTo no corresponde a un transformer de texto, sino a un sistema de reconstruccion 3D que infiere representaciones de gaussian splatting en un paso. Esta derivacion mantiene esa arquitectura y la adapta al ecosistema ComfyUI: el autor indica que los tensores fueron renombrados, las constantes plegadas y 288 capas lineales convertidas a INT8 con rotacion de convolucion ConvRot-256, mientras el resto de los pesos permanece en BF16 y FP16. Ademas, el derivado combina el modelo con el codificador visual DINOv2 ViT-L/14 y el decodificador de ocupacion de TRELLIS, componentes con licencias Apache-2.0 y MIT respectivamente.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el proceso de optimizacion (RLHF, DPO u otro) ni detalles del esquema de atencion del modelo base. El script de conversion a INT8 se publica en el repositorio del nodo ComfyUI y las cifras de rendimiento se recogen en `benchmarks.json`.

## Capacidades

- Generacion de representaciones 3D en formato de gaussian splatting a partir de una imagen de entrada, en un solo paso de inferencia.
- Salida compatible con decodificador de ocupacion importado de TRELLIS.
- Ejecucion dentro de ComfyUI mediante el node pack ComfyUI-FLiTo-INT8; los cargadores estandar de ComfyUI no leen estos pesos.
- Inferencia cuantizada en INT8 en 288 capas lineales, con atencion configurable en INT8 o 16 bits.
- Renderizado de imagenes de prueba a 384 px para evaluacion cuantitativa (PSNR frente a render FP32).
- No consta soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de thinking: la entrada es una imagen y la salida es una escena 3D.

## Casos de uso

- Prototipado de reconstruccion 3D en investigacion: el modelo genera una representacion splatting en un paso y con una huella de VRAM medida de 1,8 GB, lo que permite iterar rapido en estaciones de trabajo modestas sin cambiar la version BF16.
- Generacion de activos 3D para entornos ComfyUI: al estar empaquetado como nodo de ComfyUI, se puede insertar en flujos existentes de generacion de imagenes y convertir el resultado en representaciones 3D para previsualizacion.
- Experimentos de reconstruccion desde una sola imagen: el pipeline image-to-3D acepta una imagen y produce geometria implicta representada por gaussianos, util para prototipos academicos.
- Evaluacion de tecnicas de cuantizacion: el repo incluye `scripts/quantize.py` y `benchmarks.json`, por lo que sirve como caso de estudio reproducible al comparar INT8 ConvRot frente a BF16 en tareas perceptivas.
- Investigacion sobre decodificadores de ocupacion: la integracion del decodificador de TRELLIS permite estudiar reconstruccion volumetrica con hasta 3,8 GB de VRAM libre en GPU (segun las mediciones del autor en RTX A6000).
- Entornos de bajos recursos para investigacion: con un pico de VRAM medido de 1,8 GB y un tiempo de 0,43-0,47 s por generacion sobre RTX A6000, es viable en tarefas de laboratorio donde no se dispone de GPU de gran memoria.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en ComfyUI sobre una RTX A6000 con la memoria libre limitada a 3,8 GB. PSNR entre dos renders de 384 px con la misma semilla en FP32:

| Configuracion | Tiempo, semilla nueva | Pico de VRAM sobre ComfyUI en reposo | PSNR (Mug) | PSNR (Bouquet) |
|---|---:|---:|---:|---:|
| INT8 ConvRot, atencion INT8 | 0,43 s | 1,8 GB | 38,5 dB | 30,9 dB |
| INT8 ConvRot, atencion 16 bits | 0,47 s | 1,8 GB | 39,2 dB | 31,3 dB |
| BF16 | 0,48 s | 2,9 GB | 40,8 dB | 32,4 dB |

El autor advierte que solo son dos imagenes, que otras GPU no han sido medidas y que los numeros completos estan en `benchmarks.json`. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: 1,8 GB por encima de un ComfyUI en reposo en configuracion INT8 (atencion INT8 o 16 bits); 2,9 GB en BF16. Cifras medidas con la memoria libre de la GPU limitada a 3,8 GB.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre para la version INT8; el autor ha validado RTX A6000. No constan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de memoria, aunque no se han publicado mediciones en GPU de consumo.
- Opciones de despliegue: ComfyUI con el node pack ComfyUI-FLiTo-INT8; los cargadores estandar de ComfyUI no son compatibles. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,43 s con atencion INT8 y 0,47 s con atencion de 16 bits por generacion, medidos en una RTX A6000. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NidAll/FLiTo-1step-INT8-ConvRot-ComfyUI | no disponible | no disponible | PSNR 38,5 dB (Mug) y 30,9 dB (Bouquet) en INT8 | apple-amlr, solo investigacion | Hugging Face, repo 1,4 GB |
| apple/FLiTo | no disponible | no disponible | no disponible | apple-amlr, solo investigacion | Hugging Face |
| DINOv2 ViT-L/14 | no disponible en la informacion | no disponible | no aplica (codificador visual, componente del derivado) | Apache-2.0 | Hugging Face / Meta |
| Decodificador de ocupacion de TRELLIS | no disponible en la informacion | no disponible | no aplica (decodificador, componente del derivado) | MIT | Repositorio TRELLIS |

## Limitaciones y advertencias

- Licencia Apple AMLR: restringida a investigacion, prohibido el uso comercial. El autor declara explicitamente que el modelo no cuenta con respaldo de Apple.
- Se trata de una derivacion no oficial de apple/FLiTo, con cambios en nombres de tensores, constantes y cuantizacion que pueden alterar el comportamiento respecto al original.
- Solo es compatible con el node pack ComfyUI-FLiTo-INT8; los cargadores estandar de ComfyUI no pueden leer los pesos.
- Las mediciones de calidad y VRAM proceden de dos imagenes y una unica GPU (RTX A6000): no hay evidencia publica de generalizacion a otros dominios ni de comportamiento en otras GPU.
- La cuantizacion cuesta hasta 2,3 dB de PSNR (Mug 40,8 a 38,5 dB con atencion INT8), por lo que no es adecuada cuando se requiere fidelidad maxima.
- No se dispone de informacion sobre sesgos, limitaciones de idioma (el pipeline no procesa texto), riesgo de alucinacion en terminos de reconstruccion geometrica ni sobre entradas fuera de distribucion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NidAll/FLiTo-1step-INT8-ConvRot-ComfyUI
- Modelo base: https://huggingface.co/apple/FLiTo
- Node pack de ComfyUI: https://github.com/NidAll/ComfyUI-FLiTo-INT8
- Script de conversion: `scripts/quantize.py` (incluido en el repo)
- Resultados de benchmarks: `benchmarks.json` (incluido en el repo)
