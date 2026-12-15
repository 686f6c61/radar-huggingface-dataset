# NextNextDev/Qwen4-35B-A3B-QuadMind-LoRA

## Resumen

Qwen4-35B-A3B-QuadMind-LoRA es un adaptador LoRA (PEFT) desarrollado por NextNextDev sobre el modelo base `benthecarman/Qwen4-35B-A3B-uncensored-FP8`, una variante sin censura del Qwen4-35B-A3B con arquitectura MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos (denominación A3B). El adaptador incorpora el método propietario "QuadMind", que organiza el razonamiento en cuatro focos asimétricos (LU, RU, LD, RD) inspirados en la proporción áurea, fractales y el cuadrado de Descartes, orientados a razonamiento agéntico y edición estructural de código y geometría voxel.

El adaptador entrena 46.642.176 parámetros (r=16, alpha=16) sobre atención en BF16 con 4-Stream Hyper-Connection (hc_count=4), y reduce la pérdida de validación de 1,8821 a 1,5653 en 282,74 segundos sobre una RTX PRO 6000 Blackwell de 96 GB. Su relevancia radica en ser un ejemplo de fine-tuning ligero y reproducible sobre un MoE grande para tareas de razonamiento agéntico multi-paso, con métricas publicadas en MineBench y en sesiones de edición multi-turno.

El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en safetensors, no el modelo completo. La licencia declarada es Apache 2.0. No se dispone de información sobre idiomas soportados ni sobre el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según denominación del modelo base Qwen4-35B-A3B); adaptador LoRA PEFT con 4-Stream Hyper-Connection (hc_count=4) |
| Parametros totales | 35.000 millones (modelo base, no confirmado en la información disponible) |
| Parametros activos | 3.000 millones (denominación A3B del modelo base, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base usa FP8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de la familia Qwen4 con denominación 35B-A3B, lo que sugiere 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque estos datos no se confirman de forma explícita en la información proporcionada. El fine-tuning se realizó con atención en BF16 y una configuración LoRA de rango 16 y alpha 16, con 46.642.176 parámetros entrenables, sobre una arquitectura de 4-Stream Hyper-Connection (hc_count=4).

El método QuadMind organiza el razonamiento en cuatro focos asimétricos: LU (raíz "North Star" con invariantes constitucionales, aislamiento periférico y un archivo episódico de n-gramas 2..4 con 31 bits multi-primo más un lente de spans compartidos a 1 salto), LD (tensiones especulares del grupo D4, evaluación Descartes de 4 polos con enrutador de impasse epistémico que deriva a distintos modelos según el tipo de problema, y filtro de refracción soberano), RU (banco de trabajo constructivo de Python y vóxeles 3D con demostrador/refutador formal Z3 en MathCore con nivel de certificación C2) y RD (síntesis morfológicamente pura bajo un presupuesto de lienzo en proporción áurea 61,8% : 23,6% : 14,6%). No se especifica el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento agéntico multi-paso, con énfasis en sesiones largas de edición sin deriva (anti-drift).
- Razonamiento estructurado en cuatro focos asimétricos (LU, RU, LD, RD) según la metodología QuadMind.
- Edición y síntesis de código Python y geometría voxel 3D.
- Demostración y refutación formal con Z3 (MathCore, nivel de certificación C2).
- Enrutamiento de impasse epistémico hacia distintos modelos según el tipo de problema (pragmatismo, juicio, exhaustividad).
- Evaluación de tensiones especulares mediante el grupo D4 y el cuadrado de Descartes de 4 polos.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Razonamiento agéntico multi-paso: el adaptador está entrenado para mantener coherencia en sesiones de edición de 19 turnos con tres focos activos, lo que lo hace adecuado para pipelines de agentes que editan código o documentos de forma iterativa sin perder el contexto de la tarea original.
- Edición de código Python en producción: el foco RU integra un banco de trabajo constructivo con verificación formal mediante Z3, útil para tareas donde se requiere demostrar propiedades o refutar invariantes antes de aplicar cambios.
- Generación y edición de geometría voxel 3D: el modelo obtiene 99,09 sobre 100 en MineBench 3D Structural Score, lo que lo hace apto para herramientas de construcción asistida por IA en entornos voxel tipo Minecraft.
- Evaluación estructurada de problemas con múltiples perspectivas: el foco LD implementa el cuadrado de Descartes de 4 polos y tensiones especulares D4, adecuado para tareas de análisis que requieren contrastar hipótesis opuestas antes de decidir.
- Enrutamiento epistémico: el enrutador de impasse del foco LD permite derivar consultas a distintos modelos según su naturaleza (pragmatismo, juicio, exhaustividad), útil en sistemas orquestadores que combinan varios LLM.
- Síntesis controlada con presupuesto de espacio: el foco RD aplica un presupuesto de lienzo en proporción áurea (61,8% : 23,6% : 14,6%), adecuado para generación de contenido estructurado donde se debe respetar una jerarquía de extensión entre secciones.
- Investigación sobre fine-tuning ligero de MoE: el adaptador sirve como caso reproducible de LoRA de rango 16 sobre un MoE de 35B con métricas de convergencia publicadas (val_loss 1,8821 a 1,5653 en 282,74 s).

## Benchmarks y rendimiento

| Benchmark | DiffusionGemma-26B-A4B-QuadMind-FT | Qwen4-35B-A3B-QuadMind-FT |
|---|---|---|
| Artificial Analysis Intelligence Index (v5.0, /100) | 77,5 | 70,0 |
| MineBench 3D Structural Score (/100) | 97,7 | 99,09 |
| MineBench Double-Blind Arena Elo (Wins/Ties) | 1474,8 (W=0, T=4) | 1525,2 (W=2, T=4) |
| Sesión de edición 19 turnos y 3 focos anti-drift (/10) | 9/10 | 10/10 |

Datos de convergencia del entrenamiento: val_loss 1,8821 a 1,5653; val_token_acc 0,7008 a 0,7273; tiempo de entrenamiento 282,74 s sobre RTX PRO 6000 Blackwell 96 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es un MoE de 35B en FP8, lo que en la práctica requiere del orden de 35-40 GB en FP8 y más en BF16. El adaptador LoRA añade 46,6 millones de parámetros, despreciables frente al base.
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB, RTX PRO 6000 Blackwell 96 GB (usada en el entrenamiento). En GPUs consumer de 24 GB no cabe en FP8 sin cuantización adicional.
- Cabe en consumer GPU: no en configuración FP8 completa; requeriría cuantización a 4 bits (GGUF Q4) para acercarse a 20-24 GB, dato no confirmado en la información disponible.
- Opciones de despliegue: no especificadas en la información proporcionada; al ser un adaptador PEFT sobre un modelo base, se carga con la librería `peft` sobre el base `benthecarman/Qwen4-35B-A3B-uncensored-FP8`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QuadMind-LoRA (este) | 35B totales / 3B activos (base, no confirmado) + 46,6M LoRA | no disponible | AAII 70,0; MineBench 99,09; Elo 1525,2 | Apache 2.0 | Hugging Face (adaptador) |
| DiffusionGemma-26B-A4B-QuadMind-FT | 26B totales / 4B activos (según denominación) | no disponible | AAII 77,5; MineBench 97,7; Elo 1474,8 | no disponible | no disponible |
| benthecarman/Qwen4-35B-A3B-uncensored-FP8 | 35B / 3B activos (base) | no disponible | no disponible | no disponible | Hugging Face (base) |

## Limitaciones y advertencias

- El modelo base es una variante "uncensored", lo que implica que se han eliminado o reducido las salvaguardas de contenido; no es adecuado para despliegues en producción orientados al público sin filtros adicionales.
- El adaptador incorpora un enrutador de impasse epistémico que deriva a modelos de terceros (Gemini, Claude Fable, ChatGPT) según el tipo de problema; esto puede introducir dependencias externas y comportamientos no deterministas en producción.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual ni de tasa de alucinación; el entrenamiento con pérdida de validación de 1,5653 no garantiza precisión factual.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la longitud máxima de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible, lo que puede condicionar el uso comercial del conjunto.
- El repositorio contiene solo el adaptador (0,1 GB); el despliegue requiere descargar el modelo base `benthecarman/Qwen4-35B-A3B-uncensored-FP8` por separado.
- Las métricas publicadas (MineBench, Artificial Analysis Intelligence Index) provienen del autor y no se han verificado de forma independiente; el número de descargas y likes es 0 en el momento de la consulta.
- La terminología QuadMind (focos LU/RU/LD/RD, proporción áurea, D4, Descartes) es propietaria y no está respaldada por literatura revisada por pares en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/NextNextDev/Qwen4-35B-A3B-QuadMind-LoRA
- Modelo base: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
