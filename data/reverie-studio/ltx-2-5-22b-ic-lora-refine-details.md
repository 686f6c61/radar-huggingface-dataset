# reverie-studio/LTX-2.5-22b-IC-LoRA-Refine-Details

## Resumen
Este repositorio aloja un espejo no modificado del adaptador IC-LoRA "Refine Details" de Lightricks para el modelo de vídeo LTX-2.5 de 22.000 millones de parámetros. Lo publica la cuenta Reverie Studio para que su aplicación pueda descargar los pesos sin requerir una cuenta de Hugging Face; los pesos son idénticos byte a byte a los del repositorio oficial de Lightricks (mismo tamaño y SHA-256).

El adaptador es un LoRA de condicionamiento por imagen (IC-LoRA) para tareas de vídeo-a-vídeo: refina el detalle de un vídeo existente a su propia resolución. La referencia debe aportarse a la resolución de salida (factor de reescalado 1) y Lightricks recomienda una fuerza de 1.0. El repositorio ocupa 1,3 GB y contiene un único fichero de pesos safetensors junto con la documentación y la licencia originales.

Su relevancia radica en que permite añadir un posprocesado de detalle fiable sobre el base LTX-2.5 sin entrenar ni ajustar nada, pero su uso está condicionado por la licencia comunitaria LTX-2.x, que exige licencia de pago a entidades con ingresos anuales de 10 millones de dólares o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de condicionamiento por imagen (IC-LoRA) sobre el modelo de vídeo Lightricks/LTX-2.5 |
| Parámetros totales | 22.000 millones en el modelo base; el adaptador se distribuye como un único safetensors de 1,3 GB (número de parámetros del adaptador no disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuye en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License (texto enmendado el 11 de noviembre de 2026) |
| Formato de pesos | safetensors (`ltx-2.5-22b-ic-lora-refine-details-1.0.safetensors`) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA para vídeo-a-vídeo. Según el enunciado del pipeline, toma un vídeo de referencia a la resolución de salida y refina su detalle, sin necesidad de reescalar la referencia (factor de reescalado 1). El adaptador se carga sobre el modelo base Lightricks/LTX-2.5 de 22.000 millones de parámetros y se aplica con una fuerza recomendada de 1.0.

No hay en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el método de ajuste (RLHF, DPO u otro) ni innovaciones técnicas concretas del adaptador. Tampoco se documentan detalles de la arquitectura interna del modelo base más allá de su tamaño y su identidad.

## Capacidades
- Refinado de detalle de vídeo: mejora de nitidez, texturas y alta frecuencia sobre un vídeo ya existente.
- Edición de vídeo condicionada por vídeo de referencia (IC-LoRA) manteniendo la resolución de salida igual a la de la referencia.
- Integración como adaptador sobre LTX-2.5, sin entrenamiento adicional.
- Generación de vídeo, razonamiento, código, matemáticas, visión o audio: no documentadas para este artefacto.
- Tool calling, function calling y agentes: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento, visión o audio: no disponibles.

## Casos de uso
- Posproducción de vídeo generado: aplicar el adaptador sobre vídeos procedentes de LTX-2.5 para recuperar detalle fino (texturas, bordes) antes de distribuirlos, usando strength 1.0 y la referencia a resolución final.
- Restauración de material de archivo: pasar tomas de baja calidad por el adaptador para reforzar el detalle en escenas donde ya se dispone de una referencia al mismo encuadre y resolución.
- Mejora de renders 3D: refinar secuencias renderizadas con ruido de denoising o interpolación temporal, manteniendo la consistencia porque el condicionamiento es por vídeo completo.
- Pipelines de generación en dos etapas: generar el vídeo base con LTX-2.5 a baja fidelidad y aplicar este LoRA como segunda pasada de detalle, integrable en un workflow de difusión de vídeo.
- Prototipado en aplicaciones de escritorio: la distribución en un espejo sin autenticación de Hugging Face simplifica la descarga automática desde una app de usuario final.
- Refinado de vídeos con cámara virtual o animación: recuperar detalle en cabello, piel y telas de personajes animados cuando ya se parte de una secuencia coherente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Depende del modelo base LTX-2.5 de 22.000 millones de parámetros; el adaptador añade 1,3 GB de pesos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas; se distribuye en safetensors y depende del runtime de LTX-2.5 (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no se han encontrado alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias
- Licencia comunitaria LTX-2.x: las secciones 4 y el Anexo A (restricciones de uso) aplican íntegramente a todo usuario de los pesos.
- La Acceptable Use Policy de Lightricks es de obligado cumplimiento (versión del 3 de noviembre de 2026).
- Las entidades con ingresos anuales de 10.000.000 de dólares o más necesitan una licencia de pago de Lightricks para cualquier uso que no sea no comercial (sección 2).
- El adaptador no es autónomo: requiere cargar el modelo base LTX-2.5 de 22.000 millones de parámetros.
- La referencia debe estar a la resolución de salida (factor de reescalado 1); no se documenta comportamiento con otras resoluciones.
- Reverie Studio declara no estar afiliada ni respaldada por Lightricks.
- No hay información sobre sesgos, riesgo de alucinación visual, limitaciones de idioma ni métricas de producción en la documentación disponible.
- Los vídeos de ejemplo del repositorio original no se incluyen en este espejo.

## Enlaces
- Repositorio en Hugging Face (espejo): https://huggingface.co/reverie-studio/LTX-2.5-22b-IC-LoRA-Refine-Details
- Repositorio oficial del adaptador: https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Refine-Details
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Acceptable Use Policy: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
