# segeon/aivi-wan-nvfp4

## Resumen

`segeon/aivi-wan-nvfp4` es un paquete de pesos cuantizados para generación de vídeo a partir de imagen (image-to-video, I2V), construido sobre Wan 2.2 I2V-A14B en formato NVFP4 según la convención de LightX2V. Lo publica el usuario segeon el 24 de diciembre de 2026 bajo licencia Apache 2.0 y con la librería `diffusers` como referencia de carga.

El repositorio reúne, en un único espacio de 8,8 GB, cuatro componentes: los pesos del modelo de difusión Wan 2.2 I2V-A14B convertidos a NVFP4 (procedentes de `rockerBOO/wan2.2-I2V-A14B-nvfp4`), el codificador de texto UMT5-XXL en FP8, el VAE de Wan 2.1 y los LoRA de 4 pasos de LightX2V. El objetivo es reducir la huella de memoria y el número de pasos de inferencia frente a los pesos en BF16, de modo que la generación de vídeo sea viable en GPUs con soporte nativo de FP4.

La ficha se limita a lo declarado en el repositorio: la model card es muy escueta, el pipeline de Hugging Face figura como no disponible y no consta información sobre idiomas, benchmarks ni detalles de entrenamiento. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (familia Wan 2.2, variante I2V-A14B); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre indica la variante A14B de Wan 2.2; cifra exacta no declarada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica de forma directa en un modelo de difusión; el encoder de texto es UMT5-XXL) |
| Tipos de cuantizacion | NVFP4 para el modelo de difusión, FP8 para UMT5-XXL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatibles con `diffusers`) |
| Tamano del repositorio | 8,8 GB |
| Componentes incluidos | Wan 2.2 I2V-A14B NVFP4, UMT5-XXL FP8, VAE de Wan 2.1, LoRA de 4 pasos de LightX2V |
| Libreria | diffusers |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna: solo identifica el modelo base (Wan 2.2 I2V-A14B), el tipo de cuantización (NVFP4 para el denoiser, FP8 para el encoder de texto UMT5-XXL) y el VAE heredado de Wan 2.1. Se trata, por tanto, de una conversión de pesos de un modelo de difusión para vídeo condicionado por imagen y texto, no de un modelo entrenado desde cero. Los pesos base provienen de `rockerBOO/wan2.2-I2V-A14B-nvfp4`, publicados también con licencia Apache 2.0.

No hay datos sobre tokens de entrenamiento, composición del dataset, fases de RLHF o DPO, ni sobre innovaciones técnicas añadidas. Lo único diferencial respecto a los pesos base es el empaquetado: el reparto sigue el formato NVFP4 de LightX2V y añade los LoRA de 4 pasos del mismo ecosistema, orientados a reducir el número de pasos de muestreo (se declara una configuración de 4 pasos) y el codificador de texto en FP8 para abaratar el coste de la codificación de prompts.

## Capacidades

- Generación de vídeo a partir de imagen (I2V) con condicionamiento textual, según la familia Wan 2.2.
- Muestreo acelerado mediante los LoRA de 4 pasos de LightX2V incluidos en el repositorio.
- Ejecución con pesos cuantizados en NVFP4 y codificador de texto en FP8, lo que reduce la VRAM necesaria frente a BF16.
- Carga a través de la librería `diffusers` y del formato de pesos `safetensors`.
- No se declara soporte de tool calling, razonamiento multi-paso, modo thinking, audio ni visión general: el modelo es específicamente un generador de vídeo.
- Capacidades multilingües: no declaradas (el codificador UMT5-XXL es multilingüe por naturaleza, pero el repositorio no lista idiomas).

## Casos de uso

- Prototipado de imagen a vídeo en GPU RTX con soporte FP4: el interés principal del paquete es que las cuantizaciones NVFP4 y FP8 permiten cargar el modelo en tarjetas de 16-24 GB, algo que los pesos BF16 normalmente no permiten.
- Generación rápida de clips para previsualización: con los LoRA de 4 pasos, se puede obtener un primer borrador de animación de una imagen fija en pocos pasos de muestreo para iterar sobre el prompt.
- Búsqueda visual y creación de contenido corto: animación de fotografías de producto o ilustraciones para redes sociales, donde la salida de baja/media duración sirve como material base.
- Evaluación de cuantizaciones: el repo sirve como referencia para comparar calidad NVFP4 frente a BF16 sobre el mismo modelo base Wan 2.2 I2V-A14B.
- Integración en pipelines `diffusers` existentes: al estar en `safetensors` y con la librería declarada, encaja en servidores de inferencia ya montados sobre `diffusers` sin cambiar el código de modelo.
- Experimentación académica con modelos de difusión cuantizados: permite estudiar el impacto de FP4/FP8 en fidelidad temporal de vídeo y coherencia de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de calidad FVD, CLIP-Score, latencia ni throughput en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Con un total de pesos de 8,8 GB en el repositorio (denoiser NVFP4, UMT5-XXL FP8, VAE y LoRA), es razonable esperar que la carga encaje en GPUs de 16-24 GB, pero la VRAM real de inferencia (incluyendo activaciones y buffers del VAE) no está cuantificada.
- GPUs recomendadas: se requiere hardware con soporte NVFP4 para aprovechar la cuantización del denoiser (arquitecturas de NVIDIA con FP4 nativo); concretar el modelo exacto es responsabilidad del usuario y no está declarado.
- Cabe en GPU consumer: probablemente en tarjetas NVIDIA de gama alta con soporte FP4; no confirmado por el autor.
- Opciones de despliegue: la librería declarada es `diffusers`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles. Con 4 pasos de muestreo y LoRA aceleradores, deberían ser inferiores a un muestreo estándar, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| segeon/aivi-wan-nvfp4 | Variante A14B (cifra exacta no disponible) | no disponible | sin benchmarks | Apache 2.0 | Hugging Face, 0 descargas |
| rockerBOO/wan2.2-I2V-A14B-nvfp4 | Igual (es la fuente de los pesos) | no disponible | sin datos en la fuente | Apache 2.0 | Hugging Face |
| Wan 2.2 I2V-A14B original | no disponible en esta ficha | no disponible | no disponible | no disponible en esta fuente | publicación oficial: no disponible en esta ficha |

No hay información suficiente en el repositorio para construir una comparativa con cifras contrastadas. La única comparación defendible es estructural: `segeon/aivi-wan-nvfp4` reempaqueta los pesos de `rockerBOO/wan2.2-I2V-A14B-nvfp4` y añade el encoder FP8 y los LoRA de 4 pasos de LightX2V.

## Limitaciones y advertencias

- La model card apenas aporta información: no se declaran idiomas, limitaciones de contexto temporal ni calidad de la cuantización.
- Riesgo de artefactos de cuantización: NVFP4 y FP8 pueden degradar la coherencia temporal del vídeo frente a BF16; no hay evaluación publicada al respecto.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los componentes derivados (Wan 2.2, UMT5-XXL, VAE de Wan 2.1 y LoRA de LightX2V) en sus fuentes originales.
- Al tratarse de un paquete de pesos (repo de 8,8 GB) sin pipeline declarado, el usuario debe construir la configuración de inferencia, los parámetros de muestreo y la compatibilidad con su versión de `diffusers`.
- Sin descargas ni likes registrados: no hay evidencia de uso en producción ni de validación por parte de la comunidad.
- No es un modelo de texto: no resuelve tareas de razonamiento, código, tool calling ni agentes.

## Enlaces

- Repositorio del modelo: https://huggingface.co/segeon/aivi-wan-nvfp4
- Pesos base declarados: https://huggingface.co/rockerBOO/wan2.2-I2V-A14B-nvfp4
- Librería de carga: https://huggingface.co/docs/diffusers
- Repositorio de LightX2V (formato NVFP4 y LoRA de 4 pasos): no disponible en la información proporcionada
- Paper de Wan 2.2: no disponible en la información proporcionada
