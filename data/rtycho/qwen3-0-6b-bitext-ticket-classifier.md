# RTycho/qwen3-0.6b-bitext-ticket-classifier

## Resumen

`RTycho/qwen3-0.6b-bitext-ticket-classifier` es un adaptador PEFT (LoRA) entrenado mediante SFT con TRL sobre el modelo base `Qwen/Qwen3-0.6B`. Su nombre indica que el objetivo es la clasificación de tickets en un escenario bilingüe ("bitext"), aunque la model card no documenta ni el dataset ni las etiquetas de salida.

Se trata de un artefacto de investigación de autor individual, con 17 descargas y sin likes en el momento de la consulta, publicado bajo licencia Apache 2.0. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que se distribuyen únicamente los pesos del adaptador y no el modelo completo.

Su relevancia práctica es limitada pero concreta: permite evaluar el ajuste fino de un modelo de 0,6B parámetros para una tarea de clasificación y demuestra un flujo reproducible con PEFT 0.15.2, TRL 0.19.1, Transformers 4.53.3 y PyTorch 2.6.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-0.6B) con adaptador LoRA/PEFT |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-0.6B tiene 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles; el nombre sugiere uso bilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA aplicado sobre `Qwen/Qwen3-0.6B`, un transformer decoder-only de la familia Qwen3. El entrenamiento se realizó mediante Supervised Fine-Tuning (SFT) con la librería TRL, según las etiquetas `sft`, `trl` y `generated_from_trainer` y las versiones registradas (PEFT 0.15.2, TRL 0.19.1, Transformers 4.53.3, PyTorch 2.6.0, Datasets 3.6.0, Tokenizers 0.21.4).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, la configuración del LoRA (rango, alpha, módulos objetivo) ni innovaciones técnicas adicionales. La model card incluye únicamente la plantilla estándar de TRL con un ejemplo de generación de texto genérico que no corresponde a la tarea de clasificación declarada en el nombre del repositorio.

## Capacidades

- Clasificación de tickets: el nombre del modelo indica ajuste fino para clasificación de tickets; no se detalla el esquema de etiquetas ni el formato de salida esperado.
- Escenario bilingüe: la denominación "bitext" sugiere soporte para dos idiomas, sin especificar cuáles.
- Generación de texto: heredada del modelo base Qwen3-0.6B, aunque el ajuste fino puede haberla degradado o redirigido hacia la tarea de clasificación.
- Razonamiento y código: capacidades potenciales del modelo base Qwen3-0.6B, no verificadas tras el ajuste fino.
- Tool calling y agentes: no disponible; no se documenta soporte.
- Modo thinking: no disponible; no se documenta si el adaptador conserva las etiquetas think del modelo base.

## Casos de uso

- Clasificación automática de tickets de soporte: el adaptador puede aplicarse sobre el modelo base para asignar categorías a tickets entrantes en un flujo de atención al cliente, siempre que se validen las etiquetas y el idioma con datos propios.
- Enrutamiento de incidencias: en un sistema de helpdesk, usar la clasificación para dirigir cada ticket al equipo correspondiente (facturación, técnico, comercial) antes de la intervención humana.
- Prototipado rápido de clasificadores: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 0,6B, permite iterar sobre tareas de clasificación con requisitos de hardware muy bajos.
- Evaluación de pipelines SFT con TRL: sirve como referencia reproducible para comparar configuraciones de SFT sobre modelos pequeños en tareas de clasificación.
- Filtrado previo en bandejas de correo: clasificar mensajes entrantes bilingües para separar consultas de soporte de otro tipo de correspondencia.
- Investigación académica sobre adaptadores PEFT: útil como caso de estudio de ajuste fino de subconjuntos de parámetros en modelos de menos de 1B, con trazabilidad de versiones de framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en precisión completa (fp16/bf16) requiere aproximadamente 1,2-1,5 GB de VRAM; en cuantización de 4 bits puede bajar de 1 GB. El adaptador añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 funcionan sin problema. En entornos de servidor, A100 o H100 están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI son viables tras fusionar los pesos.
- Latencia y throughput estimados: no disponibles; para un modelo de 0,6B se espera latencia de milisegundos por petición en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTycho/qwen3-0.6b-bitext-ticket-classifier | 0,6B (base) + adaptador LoRA | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 17 descargas |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 | Hugging Face, modelo base oficial |
| Adaptadores PEFT comparables para clasificacion | Variable | Variable | No disponible | Variable | No disponible |

El modelo base Qwen3-0.6B es la alternativa directa cuando no se necesita la tarea específica de clasificación de tickets; el adaptador solo aporta valor si su ajuste fino está alineado con el dominio de uso.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, el esquema de etiquetas ni métricas de evaluación; no es posible verificar la calidad de la clasificación sin pruebas propias.
- El ejemplo de "Quick start" de la model card es una plantilla genérica de generación de texto con `model="None"`, no un ejemplo funcional de uso del adaptador.
- No se especifican los idiomas soportados; "bitext" es una inferencia del nombre, no un dato confirmado.
- Riesgo de alucinación y de deriva fuera de la tarea: el ajuste fino SFT sobre un modelo de 0,6B puede degradar capacidades generales del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base Qwen3-0.6B.
- Repositorio con muy poca tracción (17 descargas, 0 likes) y actualizado por última vez en diciembre de 2026 según los metadatos; no hay evidencia de mantenimiento.
- Para producción, es imprescindible fusionar el adaptador con el modelo base y validar el comportamiento con un conjunto de evaluación propio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/RTycho/qwen3-0.6b-bitext-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio TRL: https://github.com/huggingface/trl
