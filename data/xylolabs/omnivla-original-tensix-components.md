# Xylolabs/omnivla-original-Tensix-Components

## Resumen

OmniVLA (original) es una política de navegación robótica multimodal desarrollada originalmente por NHirose, y esta ficha corresponde a la release de Xylolabs que adapta sus pesos de inferencia para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo combina extracción de características visuales con DINOv2 y SigLIP, un backbone lingüístico derivado de Llama 2 con atención bidireccional en el prefijo, y una cabeza de regresión de acciones para producir comandos de navegación a partir de instrucciones en lenguaje natural e imágenes.

La release se distribuye como componentes de inferencia en BF16 y FP32 dentro de la carpeta `components-bf16/` (15,01 GB), sin el tokenizador ni el procesador de imagen originales, que deben aportarse desde la arquitectura base. Es relevante ahora porque permite ejecutar una política VLA de robótica en aceleradores Tenstorrent en lugar de GPU, un paso hacia despliegues de navegación autónoma con menor dependencia de CUDA.

El modelo está entrenado y etiquetado solo para inglés, se publica bajo una licencia compuesta (MIT de OmniVLA, acuerdo de comunidad Llama 2 y Apache 2.0 del backbone) y tiene un uso muy incipiente en la comunidad (44 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal VLA: extractor visual DINOv2/SigLIP + backbone tipo Llama 2 con 32 bloques bidireccionales de prefijo + cabeza de regresión de acciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (componentes de inferencia); sin cuantizaciones de menor precisión publicadas |
| Idiomas soportados | inglés (en) |
| Licencia | omnivla-mit-llama2-apache2 (MIT + Llama 2 Community License + Apache 2.0; el loader es Apache 2.0) |
| Formato de pesos | safetensors (BF16/FP32, organizados como componentes en `components-bf16/`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño OmniVLA: encodeadores visuales DINOv2 y SigLIP que extraen características del penúltimo nivel, proyecciones multimodales y de pose, un embedding de entrada, 32 bloques lingüísticos bidireccionales derivados de Llama 2, una normalización final y una cabeza de regresión de acciones. La atención bidireccional del prefijo y el recorte específico de tokens de acción del modelo original son requisitos de integración explícitamente señalados en la model card; no se debe sustituir por atención causal estándar.

La release de Xylolabs no entrena el modelo: redistribuye los pesos de inferencia de `NHirose/omnivla-original` preparados para NPU Tensix. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron fases de RLHF o DPO. Los nombres de los componentes (`llm_00`, etc.) y una utilidad `load_components.py` permiten el streaming tensor a tensor.

## Capacidades

- Navegación robótica guiada por lenguaje: genera acciones de movimiento a partir de instrucciones en inglés y observaciones visuales.
- Procesamiento multimodal visual con DINOv2 y SigLIP (extracción de características del penúltimo nivel).
- Condicionamiento por instrucción textual mediante un backbone Llama 2 con atención bidireccional en el prefijo.
- Regresión de acciones mediante cabeza dedicada (no genera texto libre como salida principal).
- Integración con flujos PyTorch y safetensors, con carga por componentes para limitar la memoria pico.
- Ejecución prevista en NPU Tensix (Wormhole, Blackhole) mediante el stack `tenstorrent/tt-metal`.
- Soporte de tool calling, agentes, visión general o modo de razonamiento: no disponible / no declarado para esta release.

## Casos de uso

- Navegación indoor de robots móviles con instrucciones en lenguaje natural: el modelo traduce consignas como "ve a la cocina" en comandos de acción usando la observación visual actual, adecuado por su diseño VLA específico para navegación.
- Despliegue en hardware Tenstorrent: integrar la política en robots o vehículos de laboratorio equipados con Wormhole o Blackhole, aprovechando la release ya preparada para Tensix y el stack `tt-metal`.
- Investigación en visión-lenguaje-acción: reproducir o extender OmniVLA cargando los componentes BF16 en PyTorch y sustituyendo la cabeza de acción para nuevas tareas.
- Streaming de pesos en dispositivos con memoria limitada: usar `iter_component` y `load_components.py` para cargar bloques `llm_XX` uno a uno y controlar el pico de memoria durante la inferencia.
- Benchmarking de portabilidad entre GPU y NPU: comparar latencia y fidelidad numérica de la política original en GPU frente a los componentes BF16 en Tensix dentro de un mismo pipeline de evaluación.
- Prototipos de asistencia a la conducción o robótica de servicio en entornos simulados: validar la política sobre entornos tipo Habitat/Gibson antes de pasar a hardware físico, dado el dominio de navegación del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de la release: 15,01 GB en `components-bf16/` (BF16/FP32), lo que orienta a un requisito de memoria del orden de decenas de GB si se cargan todos los componentes a la vez.
- Ejecución prevista en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante `tenstorrent/tt-metal`; no se declara soporte oficial en GPU NVIDIA en esta release.
- Carga en PyTorch con safetensors y streaming por componentes (`iter_component`) para reducir el pico de memoria.
- VRAM exacta para inferencia: no disponible (no se especifica en la model card).
- Latencia y throughput: no disponible.
- Opciones de despliegue documentadas: PyTorch + safetensors y el stack `tt-metal`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad con GPU de consumo: no disponible; el formato de componentes y la atención bidireccional personalizada complican un despliegue directo fuera de la arquitectura original.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-original-Tensix-Components | VLA robótica (componentes BF16/FP32 para Tensix) | no disponible | no disponible | MIT + Llama 2 + Apache 2.0 | Hugging Face (44 descargas) |
| NHirose/omnivla-original | VLA robótica original (OmniVLA) | no disponible | no disponible | MIT (con componentes Llama 2/Apache 2.0) | Hugging Face |
| Modelos VLA de navegación comparables (p. ej. variantes tipo ViNT/NoMaD) | Políticas de navegación visual | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo inglés: el modelo no declara soporte multilingüe, por lo que las instrucciones en castellano no están cubiertas.
- Requiere la arquitectura original, el tokenizador, el procesador de imagen y el mapeo de nombres de componentes; la release no los incluye y no es un checkpoint autónomo.
- Es obligatorio preservar la atención bidireccional del prefijo y el recorte de tokens de acción originales; alterarlos invalida la política.
- Licencia compuesta: incluye el acuerdo de comunidad Llama 2 y su política de uso aceptable, con obligaciones de atribución que deben respetarse en redistribuciones.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser una política de acción, los errores se manifiestan como comandos de navegación incorrectos.
- Proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- Adopción muy baja (44 descargas, 0 likes) y ausencia de benchmarks publicados: conviene validar en simulación antes de cualquier despliegue físico.
- No se especifican requisitos de memoria, latencia ni límites de contexto, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tensix-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/omnivla-original-tenstorrent-tensix/
- Stack Tenstorrent: https://github.com/tenstorrent/tt-metal
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
