# Xylolabs/omnivla-original-Tenstorrent-Tensix-Components

## Resumen
OmniVLA para Tenstorrent Tensix es un paquete de pesos de inferencia de la política de navegación OmniVLA original, redistribuido por Xylolabs y preparado para su uso en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es NHirose/omnivla-original, un sistema de visión-lenguaje-acción orientado a robótica y navegación, y este repositorio incluye únicamente los componentes de inferencia en `components-bf16/`, no el pipeline completo.

El paquete ocupa 15,0 GB e incluye extracción de características de DINOv2 y SigLIP, entradas de parches, proyección multimodal y de pose, capa de embedding, 32 bloques bidireccionales de prefijo de lenguaje, normalización final y cabeza de regresión de acciones. Los tensores se distribuyen en bfloat16 y float32, con formato safetensors, y se cargan mediante PyTorch siguiendo una utilidad incluida (`load_components.py`).

Es relevante para quienes integran OmniVLA en hardware Tenstorrent o necesitan evaluar el reparto interno de pesos de la política de navegación con precisión reducida (BF16), dado que la cuantización mixta y el acceso por componentes facilitan su portabilidad a NPU. El modelo no es un chatbot generalista: su salida es una acción de navegación regresada, no texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción multimodal con backbone Llama 2 (32 bloques bidireccionales de prefijo) + DINOv2/SigLIP; cabe de regresión de acciones |
| Parametros totales | No disponible (el paquete ocupa 15,0 GB; parámetros exactos no publicados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y FP32 (precisión mixta según componente) |
| Idiomas soportados | Inglés (en) |
| Licencia | omnivla-mit-llama2-apache2 (MIT original + Llama 2 + Apache 2.0; fichero LICENSE con mapeo de ámbitos) |
| Formato de pesos | safetensors (componentes separados en `components-bf16/`) |

## Arquitectura y entrenamiento
El modelo deriva de NHirose/omnivla-original, una política de navegación multimodal. La arquitectura combina extracción de características visuales con DINOv2 y SigLIP (características penúltimas), proyecciones multimodales y de pose, un backbone tipo Llama 2 de 32 bloques con atención bidireccional sobre el prefijo de lenguaje, normalización final y una cabeza de regresión de acciones que produce la acción de navegación.

El archivo redistribuido es una cuantización/precisión reducida (BF16 y FP32) orientada a Tensix, tal como indica `base_model_relation: quantized` sobre NHirose/omnivla-original. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La integración exige preservar la atención bidireccional del prefijo y el recorte original del token de acción; no se debe sustituir por atención causal estándar.

## Capacidades
- Predicción de acciones de navegación robótica mediante regresión (cabe de acción dedicada).
- Extracción de características visuales con DINOv2 y SigLIP para representación multimodal.
- Procesamiento multimodal: combinación de entrada visual, pose y prefijo de lenguaje.
- Soporte de atención bidireccional en 32 bloques del prefijo para condicionar la acción con contexto de instrucción.
- Ejecución orientada a NPU Tenstorrent Tensix (Wormhole, Blackhole).
- No se documentan tool calling, modo thinking, visión generativa, audio ni capacidades de agente autónomo en la información disponible.
- Idiomas: solo inglés.

## Casos de uso
- Navegación robótica en interiores: usar el modelo para predecir acciones de movimiento a partir de observaciones visuales y una instrucción en inglés; la cabeza de regresión emite la acción directamente.
- Despliegue en robot con NPU Tenstorrent: aprovechar el paquete en BF16/FP32 preparado para Wormhole y Blackhole para ejecutar la política en hardware Tensix sin GPU dedicada.
- Integración en pipeline de datos con PyTorch: cargar componentes individuales con `load_components.py` para inspeccionar, validar o recompilar el grafo de inferencia.
- Investigación en visión-lenguaje-acción: reutilizar las características de DINOv2/SigLIP y la cabeza de acción como base para experimentos de navegación condicionada por lenguaje.
- Prototipado de agentes de navegación: combinar el modelo con un planificador de alto nivel que aporte instrucciones de prefijo de lenguaje mientras el modelo resuelve la acción de bajo nivel.
- Evaluación de hardware Tenstorrent: usarse como caso de prueba para medir latencia y throughput de componentes grandes en BF16 sobre Tensix.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Paquete de pesos: 15,0 GB en BF16/FP32; la VRAM o memoria NPU necesaria para inferencia no se especifica en la información disponible.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) según la model card.
- GPU consumer: no se documenta compatibilidad ni requisitos para GPU, aunque los pesos en safetensors pueden cargarse con PyTorch en GPU si se dispone de memoria suficiente (no confirmado).
- Opciones de despliegue: PyTorch + safetensors con la utilidad `load_components.py`; `tenstorrent/tt-metal` para el backend Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVLA (Tenstorrent Tensix, este repo) | No disponible | No disponible | Navegación robótica VLA | omnivla-mit-llama2-apache2 | Hugging Face (23 descargas) |
| NHirose/omnivla-original | No disponible | No disponible | Navegación robótica VLA | MIT + Llama 2 + Apache 2.0 | Hugging Face (base original) |
| Otros VLA robóticos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información detallada de modelos comparables en la búsqueda web aportada; se recomienda contrastar con la versión original NHirose/omnivla-original.

## Limitaciones y advertencias
- Paquete de componentes, no un modelo end-to-end: requiere arquitectura original, tokenizer, procesador de imágenes y mapeo de nombres de componente; sin ellos no funciona.
- Debe preservarse la atención bidireccional del prefijo y el recorte del token de acción; alterarlos degrada o invalida la inferencia.
- Idioma limitado a inglés; no hay evidencia de rendimiento multilingüe.
- Sesgos y riesgo de alucinación: no documentados, pero al ser una política de navegación la salida es una acción, no texto; errores de predicción pueden traducirse en movimientos incorrectos.
- Licencia compuesta: obligaciones simultáneas de MIT (OmniVLA), Llama 2 (acuerdo comunitario y política de uso aceptable) y Apache 2.0; el uso comercial debe revisarse contra el acuerdo Llama 2. El loader se licencia solo bajo Apache 2.0.
- Marcas registradas de Tenstorrent; proyecto comunitario no afiliado ni respaldado por Tenstorrent Inc.
- No se documentan benchmarks, latencia ni requisitos de memoria específicos para producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix-Components
- Modelo original: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/omnivla-original-tenstorrent-tensix/
- Backend Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
