# preconquer/computer-use-2b-v1

## Resumen

`preconquer/computer-use-2b-v1` es un modelo multimodal de 2.213 millones de parámetros orientado a la selección de acciones en interfaces gráficas (computer use): dado un par instrucción + captura de pantalla, elige el candidato de acción correcto entre varias opciones. Lo desarrolla el usuario `preconquer` y deriva de `vllm-sr/d3.1-nano`, a su vez basado en `Qwen/Qwen3.5-2B`, una arquitectura híbrida de 24 capas con Gated DeltaNet, Full Attention y codificador de visión.

La modificación respecto al modelo base consiste en un LoRA de rango 16 fusionado en las 24 capas de texto tras una época de entrenamiento con el motor de ajuste en Rust `sicu` (Self-Improving Computer Use), manteniendo intactos los pesos del codificador de visión y de la cabeza de lectura. El modelo se etiqueta como "System-1", es decir, un selector de acciones rápido de un solo paso, que puede combinarse con verificación de candidatos en varios pases para mejorar la precisión a costa de latencia.

Su relevancia radica en que ataca una tarea concreta de agentes de escritorio y navegador con un modelo pequeño (2B) y licencia Apache 2.0, publicando además una evaluación controlada por procedimiento de inferencia (un pase, verificación de lista corta y verificación de todos los candidatos) con intervalos de confianza y pruebas de McNemar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas de texto Gated DeltaNet + Full Attention, más codificador de visión (herencia de Qwen3.5-2B vía `vllm-sr/d3.1-nano`) |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (esquema de tensores y readout originales de `d3.1-nano`), librería `transformers` con `custom_code` |
| Pipeline | `image-text-to-text` |
| Modelo base | `vllm-sr/d3.1-nano` |
| Tamaño del repositorio | 22,2 GB |

## Arquitectura y entrenamiento

El modelo hereda el backbone de `vllm-sr/d3.1-nano`, derivado de `Qwen/Qwen3.5-2B`: 24 capas de texto que combinan Gated DeltaNet (atención lineal con estado recurrente) y Full Attention, junto con un codificador de visión que procesa las capturas de pantalla. La cabeza de lectura (readout) y el codificador de visión conservan los pesos originales del upstream.

El ajuste se realizó con el motor `sicu` (Self-Improving Computer Use), escrito en Rust, aplicando un LoRA de rango 16 sobre todas las capas de texto durante una época, posteriormente fusionado en `model.safetensors`. El autor documenta que un checkpoint LoRA anterior no superó la puerta de validación (`val`): la precisión en holdout cayó de 85,94% a 83,85% y en OmniAct de 95,31% a 78,12%; además, al intercambiar las instrucciones el modelo seguía eligiendo el objetivo original el 37,52% de las veces (frente al 21,43% del base), lo que sugiere que parte de la ganancia en el split de confirmación puede provenir de señales distintas de la instrucción. El 18 de diciembre de 2026 un LoRA multicapa de una época sustituyó al puntero de rango 64 anterior.

## Capacidades

- Selección de acciones de interfaz gráfica: elección de candidato (elemento, coordenada o acción) a partir de una captura de pantalla y una instrucción en lenguaje natural.
- Procesamiento multimodal imagen-texto mediante el codificador de visión heredado.
- Razonamiento de un solo paso ("System-1"), adecuado para decisiones rápidas de bajo coste computacional.
- Verificación de candidatos en varios pases: el mismo modelo puede puntuar una lista corta o todos los candidatos para elevar la precisión (hasta 92,86% de media macro en el split de confirmación).
- Integración con `transformers` y pesos compatibles con el esquema de tensores de `d3.1-nano`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso autónomo: no disponible; el modelo está orientado a la decisión puntual, no al bucle de agente completo.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think), audio u otras modalidades: no disponible.

## Casos de uso

- Automatización de tareas de escritorio: dado un objetivo ("abrir el menú de exportación y guardar como PDF"), el modelo puntúa los elementos visibles de la captura y devuelve la acción más probable; su coste de 2B permite ejecutarlo en local junto al bucle de control del agente.
- Agentes de navegador web: selección de enlaces, botones y campos de formulario en páginas renderizadas, con verificación de lista corta para reducir clics erróneos en flujos críticos.
- Reranking de candidatos generados por otro modelo: un planificador grande propone N acciones y `computer-use-2b-v1` actúa como verificador (procedimiento "every candidate verified"), elevando la precisión de 72,19% a 92,86% en el split de confirmación a cambio de ~1,8-2,2 s de latencia media.
- Agentes RPA en entornos corporativos con requisitos de licencia permisiva: Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribución no comercial.
- Evaluación y depuración de pipelines de computer use: el modelo sirve como referencia reproducible con métricas por benchmark (ScreenSpot-v2, ScreenSpot-Pro, OSWorld-G, Mind2Web) e intervalos de confianza publicados.
- Investigación en weight-space programming: el repositorio documenta el proceso de edición de pesos (LoRA fusionado) y los informes comparativos, útil como caso de estudio de ajuste eficiente sobre modelos híbridos SSM/atención.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser un modelo de 2B en BF16, cabe en GPUs de consumo para prototipado y en GPUs de 24 GB para producción con margen.

## Benchmarks y rendimiento

Los resultados son precisión de selección de candidato en opción múltiple sobre un split de confirmación con imágenes disjuntas (1.050 muestras, 150 por cada uno de 7 benchmarks de visión). No son las métricas oficiales de cada benchmark y no deben compararse con el SOTA de leaderboards. Cada celda es la media macro de los 7 benchmarks con intervalo de confianza de Wilson al 95%.

| Modelo | Un pase | Verificación de lista corta | Todos los candidatos verificados |
|---|---:|---:|---:|
| VLX-Decide-2B | 68,86% [66,0; 71,6] | 84,48% [82,2; 86,5] | 89,24% [87,2; 91,0] |
| d3.1-nano (base) | 55,71% [52,7; 58,7] | 84,67% [82,4; 86,7] | 86,57% [84,4; 88,5] |
| computer-use-2b-v1 | 72,19% [69,4; 74,8] | 88,00% [85,9; 89,8] | 92,86% [91,1; 94,3] |

Desglose por benchmark (precisión en %, n = 150 por benchmark):

| Modelo | ScreenSpot-v2 | ScreenSpot-Pro | OSWorld-G | Mind2Web | UI-Vision* | VenusBench-GD* | OmniAct* | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Un pase: VLX-Decide-2B | 80,0 | 57,3 | 76,0 | 78,7 | 57,3 | 74,7 | 58,0 | 68,9 |
| Un pase: d3.1-nano (base) | 68,0 | 42,0 | 65,3 | 68,0 | 38,7 | 57,3 | 50,7 | 55,7 |
| Un pase: computer-use-2b-v1 | 82,0 | 67,3 | 80,0 | 88,7 | 59,3 | 68,0 | 60,0 | 72,2 |
| Lista corta: VLX-Decide-2B | 92,7 | 87,3 | 86,7 | 86,0 | 73,3 | 88,0 | 77,3 | 84,5 |
| Lista corta: d3.1-nano (base) | 93,3 | 90,0 | 77,3 | 88,0 | 81,3 | 88,7 | 74,0 | 84,7 |
| Lista corta: computer-use-2b-v1 | 97,3 | 94,7 | 84,0 | 96,7 | 80,0 | 92,0 | 71,3 | 88,0 |
| Todos verificados: VLX-Decide-2B | 96,7 | 90,0 | 92,0 | 89,3 | 84,7 | 92,7 | 79,3 | 89,2 |
| Todos verificados: d3.1-nano (base) | 97,3 | 89,3 | 78,7 | 92,0 | 83,3 | 91,3 | 74,0 | 86,6 |
| Todos verificados: computer-use-2b-v1 | 99,3 | 94,7 | 90,0 | 96,7 | 95,3 | 96,7 | 77,3 | 92,9 |

\* Benchmarks de holdout, nunca usados para ajustar los pesos.

Holdout (3 benchmarks nunca usados para ajustar: UI-Vision, VenusBench-GD, OmniAct), media macro de 7:

| Modelo | Un pase | Verificación de lista corta | Todos los candidatos verificados |
|---|---:|---:|---:|
| VLX-Decide-2B | 63,33% | 79,56% | 85,56% |
| d3.1-nano (base) | 48,89% | 81,33% | 82,89% |
| computer-use-2b-v1 | 62,44% | 81,11% | 89,78% |

Coste por pregunta:

| Procedimiento | Pases medios | Latencia media |
|---|---:|---:|
| Un pase | 1,00 | 509-526 ms |
| Verificación de lista corta | 2,74-4,14 | 849-1166 ms |
| Todos los candidatos verificados | 8,85 | 1788-2195 ms |

Significación estadística frente al base `d3.1-nano` en las mismas preguntas: un pase +16,48 pp (McNemar exacto p < 0,0001); lista corta +3,33 pp (p = 0,0046); todos verificados +6,29 pp (p < 0,0001). Frente a VLX-Decide-2B con todos los candidatos verificados: +3,62 pp (30 perdidas / 68 ganadas, McNemar exacto p = 0,0002).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2,213 mil millones de parámetros, en BF16 los pesos ocupan aproximadamente 4,4 GB; a 8 bits, unos 2,2 GB; a 4 bits, unos 1,1 GB (estimación propia a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de consumo con 8 GB o más en BF16 y para GPUs de datacenter (A100, H100) en despliegues concurrentes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que el codificador de visión y el contexto elegido quepan en memoria.
- Opciones de despliegue: `transformers` (librería declarada, con `custom_code`); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media por pregunta de 509-526 ms con un pase, 849-1166 ms con verificación de lista corta y 1788-2195 ms con verificación de todos los candidatos (8,85 pases medios). El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media macro (un pase) | Media macro (todos verificados) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| computer-use-2b-v1 | 2,21B | No disponible | 72,19% | 92,86% | Apache 2.0 | Hugging Face |
| VLX-Decide-2B | No disponible | No disponible | 68,86% | 89,24% | No disponible | No disponible |
| d3.1-nano (base) | No disponible (base de 2B) | No disponible | 55,71% | 86,57% | Apache 2.0 | Hugging Face |

Los tres modelos se evaluaron con el mismo protocolo y sobre las mismas preguntas. No se dispone de datos de contexto, licencia ni disponibilidad de VLX-Decide-2B en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de atender a señales espurias: al intercambiar las instrucciones, el checkpoint LoRA elegía el objetivo original el 37,52% de las veces (frente al 21,43% del base), lo que indica que parte de la ganancia puede no depender de la instrucción.
- El checkpoint LoRA no superó la puerta de validación interna: la precisión en holdout cayó de 85,94% a 83,85% y en OmniAct de 95,31% a 78,12%; el autor lo advierte explícitamente.
- Las métricas publicadas son de selección de candidato en opción múltiple, no las métricas oficiales de cada benchmark, y no son comparables con el SOTA de leaderboards.
- El rendimiento depende fuertemente del procedimiento de inferencia: la precisión sube de 72,19% a 92,86% al pasar de un pase a verificar todos los candidatos, con latencia de hasta ~2,2 s por pregunta.
- En el holdout de 3 benchmarks, el modelo no supera a VLX-Decide-2B en un pase (62,44% frente a 63,33%) ni al base en verificación de lista corta (81,11% frente a 81,33%).
- GUI-360° no está incluido en el split de confirmación porque sus muestras carecen de capturas de pantalla.
- Capacidades multilingües no documentadas; el modelo está orientado a decisiones de un solo paso y no a razonamiento multi-paso autónomo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de `vllm-sr/d3.1-nano` y `Qwen/Qwen3.5-2B`, cuyas condiciones conviene verificar en la cadena de dependencias.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/preconquer/computer-use-2b-v1
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Repositorio GitHub: https://github.com/gogoymh/self-improving-computer-use
- Licencia: https://huggingface.co/preconquer/computer-use-2b-v1/blob/main/LICENSE
- Informes citados en la model card: `reports/split-manifest-v2.json`, `reports/lora-v1-report.json`, `reports/wsp-v2-report.json` (en el repositorio GitHub)
