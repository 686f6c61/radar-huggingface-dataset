# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix es una cuantización en formato block-floating-point (bfloat4_b) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, derivado a su vez de Qwen/Qwen3.6-35B-A3B. El respositorio está orientado al stack de Tenstorrent (tt-metal/ttnn), es decir, a la ejecución sobre aceleradores Tensix, y mantiene el pipeline de text-generation y la licencia Apache 2.0.

El modelo pertenece a la familia Qwen3.6 con arquitectura MoE (qwen3_5_moe) y una nomenclatura de 35B totales y 3B activos, lo que lo sitúa en la categoría de modelos "grandes en parámetros pero ligeros en cómputo activo". La variante de Xylolabs añade dos capas de especialización: por un lado, el ajuste "Uncensored" de HauhauCS, que elimina parte de los filtros de rechazo del modelo base, y por otro, la cuantización optimizada para hardware de Tenstorrent.

Es relevante para desarrolladores que trabajen con aceleradores Tenstorrent o que necesiten desplegar un modelo MoE de gran tamaño en memoria reducida mediante cuantización BFP. El acceso al repositorio está restringido y requiere aceptar las condiciones en Hugging Face; el tamaño del repo es de 69,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe); transformer con mezcla de expertos |
| Parametros totales | 35B (según nomenclatura; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point (bfloat4_b) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado, compatible con transformers y ttnn) |

## Arquitectura y entrenamiento

Arquitectura MoE basada en la familia Qwen3.5/Qwen3.6: transformer denso con capas de mezcla de expertos, con aproximadamente 35B parámetros totales y unos 3B activos por token. La cuantización aplicada es block-floating-point con formato bfloat4_b, que agrupa pesos en bloques y almacena un exponente compartido por bloque junto con mantisas reducidas, reduciendo el tamaño en memoria sin conversiones a entero de punto fijo.

El modelo base es Qwen/Qwen3.6-35B-A3B; sobre él, HauhauCS realizó un ajuste "Uncensored/Aggressive" orientado a reducir los rechazos de contenido. Xylolabs añadió la adaptación al stack de Tenstorrent (tt-metal/ttnn), lo que implica kernels y formatos de pesos específicos para Tensix. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento y codigo: capacidades heredadas de la familia Qwen3.6 (sin datos concretos en la informacion disponible).
- Multimodalidad de entrada: el tag image-text-to-text indica soporte de entrada de imagen y texto.
- Ajuste uncensored: reducción de filtros de rechazo, orientado a generación sin negativas.
- Ejecución en hardware Tenstorrent via tt-metal/ttnn (tag específico del repo).
- Soporte de tool calling, agentes y thinking mode: no confirmado en la información disponible.

## Casos de uso

- Investigacion de alineación y censura: comparar respuestas de la variante "uncensored" frente al modelo base para estudiar sesgos y filtros de rechazo en entornos controlados.
- Despliegue en aceleradores Tenstorrent: evaluación de modelos MoE sobre hardware Tensix con la cuantización bfloat4_b, midiendo ahorro de memoria frente a bfloat16.
- Generacion de texto en entornos con memoria limitada: el formato block-floating-point reduce la huella de los 35B parámetros totales, permitiendo ejecutar el modelo en dispositivos con menos memoria.
- Experimentación con cuantización BFP: análisis de la pérdida de calidad de bfloat4_b frente a cuantizaciones de 8 bits o 4 bits enteras.
- Aplicaciones creativas y roleplay: la variante uncensored permite narrativas y conversaciones sin los rechazos típicos del modelo base.
- Procesamiento de entradas mixtas image-text: el tag image-text-to-text habilita tareas que combinan imagen y texto (si el stack de inferencia lo soporta; no confirmado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 69,3 GB; la cuantización bfloat4_b reduce la huella frente al modelo en bfloat16, pero no se proporciona cifra exacta.
- GPU recomendadas: el modelo está orientado a aceleradores Tenstorrent Tensix; no se indican GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: stack Tenstorrent (tt-metal/ttnn); compatibilidad con transformers. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | gated en Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / 3B activos (sin verificar) | no disponible | no disponible | no disponible |

Rendimiento: no disponible para ninguno de los modelos en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los filtros de rechazo: puede generar contenido inapropiado, ofensivo o inseguro, por lo que no es recomendable en productos de cara al público sin moderación adicional.
- Riesgo de alucinación: no se dispone de datos de evaluación que permitan cuantificarlo.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el acceso al repo es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- La cuantización bfloat4_b puede degradar la calidad frente al modelo en bfloat16; no hay benchmarks que lo cuantifiquen.
- Orientado a hardware Tenstorrent: el despliegue en GPU convencionales no está confirmado y puede requerir conversiones adicionales.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de la nomenclatura.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo base intermedio: HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (ruta referenciada en el repo)
- Modelo base original: Qwen/Qwen3.6-35B-A3B (ruta referenciada en el repo)
