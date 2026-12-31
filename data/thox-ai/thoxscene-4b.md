# Thox-ai/ThoxScene-4B

## Resumen

ThoxScene-4B es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B, desarrollado por Thox-ai (THOX.ai), especializado en la generación de escenas 3D interactivas de Three.js. El modelo recibe una descripción en lenguaje natural y devuelve un único archivo HTML autocontenido con la escena renderizada: geometría, materiales, iluminación, animación y controles de cámara en línea. Está diseñado para ejecutarse en los dispositivos propietarios de THOX (ThoxMini, ThoxClip y ThoxKey), con cuantizaciones GGUF ligeras y una ventana de contexto de 32 768 tokens.

La arquitectura es la de Qwen3.5-4B, un transformer denso de 4B parámetros, con un adapter LoRA de rango 64 (v2-lora-r64) sobre el modelo base ccore/Qwen3.5-4B-3D-Coder. El modelo es relevante porque demuestra que un modelo de 4B cuantizado a Q4_K_M (2,71 GB) puede generar código de render 3D complejo en hardware de consumo, con una tasa de escenas render-válidas one-shot del 70,8% frente al 20,8% del base.

El estado declarado por el autor es "baseline documentado": no alcanzó los umbrales pre-registrados de promoción, y un segundo intento de full fine-tuning rindió peor. Se debe tratar como un baseline funcional con un modo de fallo residual conocido (disciplina de variables en generaciones largas), no como un release con gate pasado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B) |
| Parametros totales | 4B (tamaño nominal del base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (según tabla de dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (2,71 GB), Q5_K_M (3,07 GB), Q8_0 (4,48 GB); FP16 safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16 y adapter LoRA), GGUF |

## Arquitectura y entrenamiento

ThoxScene-4B parte de Qwen/Qwen3.5-4B y su derivado ccore/Qwen3.5-4B-3D-Coder (especializado en código 3D). El ajuste se realizó mediante LoRA de rango 64 (build v2-lora-r64), con un adapter de 519 513 832 bytes (520 MB). El repo incluye tanto el adapter como los pesos completos en safetensors FP16 (9,08 GB cada shard de model.safetensors) y los GGUF cuantizados.

El entrenamiento no documenta número de tokens, composición del dataset ni técnicas de RLHF/DPO. El autor declara haber realizado dos intentos: el LoRA r64 (shipped) y un full fine-tune que puntuó peor. No hay información sobre decodificación especulativa, attention linear ni otras innovaciones técnicas.

## Capacidades

- Generación de escenas 3D interactivas en Three.js: recibe una descripción en lenguaje natural y devuelve un archivo HTML autocontenido con geometría, materiales, iluminación, animación y controles de cámara en línea.
- Generación de código: sintaxis JS válida en el 91,7% de los casos (evaluación held-out del autor).
- Razonamiento matemático: GSM8K 81,3%, MATH niveles 1–4 62,0%.
- Razonamiento general: ARC-Challenge 92,7%.
- Tool calling / function calling: 95,2% de llamadas nativas realizadas; 49,3% de coincidencia exacta; 98,0% de no-llamada cuando ninguna herramienta aplica.
- Modo thinking: el modelo soporta etiquetas think (activo en la evaluación estándar de THOX).
- Multilingüe: solo inglés (en).
- Capacidad especial: especialización en código 3D y render Three.js; diseño on-device para dispositivos THOX.

## Casos de uso

- Generación automatizada de escenas 3D para prototipado: el desarrollador describe una escena ("una sala con una mesa, luz cálida y cámara orbitando") y el modelo devuelve un HTML autocontenido listo para abrir en el navegador, sin dependencias externas.
- Educación y demos de Three.js: el modelo genera ejemplos ejecutables de geometría, materiales y animación, útiles para explicar conceptos 3D a estudiantes o en documentación interactiva.
- Prototipado de experiencias web interactivas: útil para maquetar escenas 3D en webs de producto o catálogos interactivos, con la ventaja de que el HTML resultante es autocontenido y fácil de incrustar.
- Agente de construcción de escenas multi-paso: con 32 768 tokens de contexto y tool calling, el modelo puede encadenar descripciones parciales, invocar herramientas de validación y refinar la escena en varios turnos.
- Generación de código en pipelines de CI/CD: se puede integrar como paso que convierte descripciones en escenas y valida sintaxis JS (91,7% válidas) antes de publicar en un repositorio de demos.
- Despliegue en dispositivos embebidos: con Q4_K_M (2,71 GB) y un pico de RAM medido de 4 437 MB, cabe en placas Allwinner A733 con 12 GB (ThoxMini, ThoxClip) y en un PC host con 8 GB (ThoxKey).
- Asistente de chat con function calling: el 95,2% de llamadas nativas y el 98,0% de abstención cuando ninguna herramienta aplica lo hacen apto para asistentes que deciden cuándo invocar herramientas.

## Benchmarks y rendimiento

Evaluación estándar THOX (una ejecución el 2026-12-03, Ollama 0.40.17, thinking activo, 150 ítems por set, semilla por ítem, prompt de sistema plano). El autor advierte que el base no se midió y que las diferencias pequeñas deben tratarse como empates (±4 puntos a 150 ítems).

| Test | Base | ThoxScene-4B |
|---|---|---|
| GSM8K accuracy | no medido | 81,3% |
| MATH L1–4 accuracy | no medido | 62,0% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: native call made | no medido | 95,2% |
| Tool calls: exact match | no medido | 49,3% |
| No call when no tool fits | no medido | 98,0% |
| GSM8K median reply tokens | no medido | 802 |
| MATH median reply tokens | no medido | 1 318 |
| ARC median reply tokens | no medido | 341 |

Evaluación held-out de render (sección de la card anterior, no re-medida para esta página):

| Métrica | ThoxScene-4B | Base upstream |
|---|---|---|
| Escenas render-válidas one-shot | 17/24 (70,8%) | 20,8% |
| JS syntax-valid | 91,7% | no disponible |
| Truncation at token cap | 4,2% | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M 2,71 GB de archivo con pico de RAM medido de 4 437 MB; Q5_K_M 3,07 GB; Q8_0 4,48 GB; FP16 9,08 GB por safetensors.
- Pico medido en dispositivos THOX: 4 437 MB con contexto de 32 768 y Q4_K_M.
- GPU recomendadas: no se especifican en la información; el modelo está orientado a on-device (Allwinner A733 con 12 GB en ThoxMini/ThoxClip; host PC con 8 GB asumidos para ThoxKey).
- Cabe en GPU de consumo: por tamaño de archivo sí (Q4_K_M de 2,71 GB), pero no se proporcionan mediciones en GPU concretas (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxscene-4b`), llama.cpp (GGUF), safetensors para frameworks compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxScene-4B | 4B | 32 768 | apache-2.0 | Ollama, GGUF, safetensors | Fine-tune LoRA r64 de Qwen3.5-4B-3D-Coder; 70,8% render-válidas |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Hugging Face | Base; sin medición publicada en esta card |
| ccore/Qwen3.5-4B-3D-Coder | 4B | no disponible | no disponible | Hugging Face | Base de la rama 3D; sin medición publicada en esta card |

No se dispone de datos comparativos de otros modelos de generación de escenas 3D en la información proporcionada.

## Limitaciones y advertencias

- Estado declarado por el autor: "baseline documentado", no gate-passed. No alcanzó los umbrales pre-registrados de promoción; el full fine-tune alternative puntuó peor.
- Modo de fallo residual conocido: disciplina de variables en generaciones largas.
- Exactitud de tool calling limitada: 49,3% de coincidencia exacta, aunque 95,2% realiza llamada nativa.
- Evaluaciones con muestras pequeñas: 150 ítems por set (±4 puntos) y algunas submuestras de 50 ítems (±7 puntos); las diferencias cercanas deben considerarse empates.
- Solo inglés: el modelo no soporta otros idiomas.
- Sin base comparativa publicada: no hay resultados del modelo base en la evaluación THOX, ni tag de librería Ollama o GGUF público del base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-4B no se detallan en la información proporcionada.
- Recuento de parámetros sin verificar: no se debe inferir tamaño de pesos ni VRAM a partir del recuento.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxScene-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Base 3D: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Badges: https://huggingface.co/Thox-ai/ThoxScene-4B/resolve/main/assets/thoxscene-4b-badges.svg
- Diagrama de stack: https://huggingface.co/Thox-ai/ThoxScene-4B/resolve/main/assets/thoxscene-4b-stack.svg
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/ThoxScene-4B/resolve/main/assets/devices.svg
- Gráfica de precisión: https://huggingface.co/Thox-ai/ThoxScene-4B/resolve/main/assets/thoxscene-4b-accuracy.png
- Gráfica de tool calling: https://huggingface.co/Thox-ai/ThoxScene-4B/resolve/main/assets/thoxscene-4b-tools.png
- Gráfica de tokens: https://huggingface.co/Thox-ai/ThoxScene-4B/resolve/main/assets/thoxscene-4b-tokens.png
- Ollama: `ollama run Thox-ai/thoxscene-4b`
