# Xylolabs/omnivla-original-Tenstorrent-Tensix-Components

## Resumen

OmniVLA es una política de navegación robótica de tipo vision-language-action (VLA) desarrollada originalmente por NHirose. Este repositorio, publicado por Xylolabs, redistribuye únicamente los pesos de inferencia de la política de navegación preparados para las NPU Tensix de Tenstorrent (Wormhole y Blackhole), empaquetados en el directorio `components-bf16/` en formato safetensors con precisión BF16 y FP32.

El paquete no es un modelo completo: excluye las cabezas de lenguaje y visión no utilizadas, los bloques finales de visión, la cabeza de distancia y el adaptador LoRA separado. Lo que sí incluye es la extracción de características penúltimas de DINOv2/SigLIP, las entradas de parches, la proyección multimodal y de pose, el módulo de embedding, 32 bloques bidireccionales de prefijo de lenguaje, la normalización final y la cabeza de regresión de acciones.

Su relevancia radica en que permite ejecutar la política de navegación de OmniVLA sobre hardware de Tenstorrent, una alternativa a GPU para despliegue en robótica, con un desglose por componentes que facilita la carga selectiva de tensores y la integración en pipelines de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con backbone de lenguaje tipo Llama 2 y extractores de visión DINOv2/SigLIP; 32 bloques bidireccionales de prefijo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (sin cuantizacion entera documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | omnivla-mit-llama2-apache2 (MIT de OmniVLA + acuerdo comunitario Llama 2 + Apache 2.0 del backbone) |
| Formato de pesos | safetensors (carpeta `components-bf16/`, 15,01 GB) |

## Arquitectura y entrenamiento

La arquitectura combina extracción de características visuales con DINOv2 y SigLIP, proyección multimodal y de pose, y un tronco de lenguaje heredado de Llama 2 con 32 bloques de prefijo bidireccional. La salida es una cabeza de regresión de acciones que produce comandos de navegación. El paquete conserva la atención bidireccional del prefijo y el recorte original de tokens de acción, que deben respetarse al integrar el modelo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es `NHirose/omnivla-original`, y este repositorio es una preparación de pesos para NPU Tensix, no un reentrenamiento. Se excluyen las cabezas de lenguaje y visión no usadas, los bloques finales de visión, la cabeza de distancia y el adaptador LoRA.

## Capacidades

- Navegación robótica basada en visión: genera acciones de navegación a partir de observaciones visuales y de pose.
- Extracción de características visuales con DINOv2/SigLIP (características penúltimas).
- Procesamiento multimodal con proyección de pose e inputs de parches.
- Regresión de acciones mediante cabeza dedicada.
- Inferencia sobre NPU Tensix de Tenstorrent (Wormhole, Blackhole).
- Carga selectiva por componentes mediante el script `load_components.py`.
- No incluye generación de texto libre, tool calling, agentes ni capacidades multilingües más allá del inglés.

## Casos de uso

- Navegación autónoma de robots móviles en interiores: el modelo consume observaciones visuales y de pose y produce comandos de acción, adecuado para políticas de navegación punto a punto en robots con NPU Tenstorrent.
- Despliegue en hardware Tensix: permite ejecutar la política en Wormhole o Blackhole sin depender de GPU, útil en plataformas robóticas con restricciones de consumo.
- Integración en pipelines de robótica con carga selectiva: el script `load_components.py` permite transmitir componentes individuales (por ejemplo `llm_00`), facilitando la gestión de memoria en dispositivos con VRAM limitada.
- Investigación en VLA: sirve como referencia para estudiar atención bidireccional de prefijo y regresión de acciones en políticas de navegación.
- Evaluación comparativa de backbones de visión: al conservar DINOv2/SigLIP, permite analizar el impacto de las características visuales en la navegación.
- Prototipado de sistemas de navegación en simulación: los pesos en BF16/FP32 pueden cargarse en PyTorch para validar la política antes de portarla a NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 15,01 GB en disco en BF16/FP32; la memoria de inferencia depende de los componentes cargados y no está documentada.
- GPU recomendadas: no disponible (el destino principal son NPU Tensix de Tenstorrent: Wormhole y Blackhole).
- Compatibilidad con GPU de consumo: no disponible; el tamaño del paquete (15 GB) sugiere que no cabe en GPU de consumo de gama media sin carga selectiva por componentes.
- Opciones de despliegue: PyTorch con safetensors y el cargador `load_components.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OmniVLA (este paquete, Tensix) | VLA de navegación, pesos parciales BF16/FP32 | no disponible | omnivla-mit-llama2-apache2 | Hugging Face, 15,01 GB |
| NHirose/omnivla-original | VLA de navegación completo | no disponible | MIT + Llama 2 + Apache 2.0 | Hugging Face |
| Otros VLA de navegación | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre alternativas.

## Limitaciones y advertencias

- El paquete no es un modelo completo: faltan cabezas de lenguaje y visión, bloques finales de visión, cabeza de distancia y adaptador LoRA; requiere la arquitectura, tokenizador, procesador de imagen y mapeo de nombres de componentes originales.
- Debe preservarse la atención bidireccional del prefijo y el recorte original de tokens de acción; ignorarlo produce resultados incorrectos.
- Solo soporta inglés en las etiquetas declaradas; no hay capacidades multilingües documentadas.
- Licencia compuesta (MIT + acuerdo comunitario Llama 2 + Apache 2.0): el uso comercial está sujeto a la política de uso aceptable de Llama 2; revisar `LICENSE` y `NOTICE`.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no documentado para este paquete; al ser una política de acciones, los errores se manifiestan como comandos de navegación incorrectos.
- Sin benchmarks publicados; no hay evidencia de rendimiento en producción en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
