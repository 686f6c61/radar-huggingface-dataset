# wildwoodai/customer-simulator-vlm

## Resumen

CustomerVLM es un conjunto de dos adaptadores LoRA de rango 32 sobre el modelo base `mlx-community/Qwen2.5-VL-7B-Instruct-4bit`, desarrollado por wildwoodai. Su propósito es simular el comportamiento de usuarios reales frente a interfaces de aplicaciones a partir únicamente de píxeles del viewport, sin acceso a HTML, DOM ni código fuente. Incluye dos personas diferenciadas: un adulto no técnico (`adult-v4.5-grpo`) y un niño de 7 años usando una app educativa en iPad (`kids-v3.1-swa`).

El modelo resuelve un problema concreto en el ámbito de la investigación de experiencia de usuario (UX) y la evaluación de interfaces: generar trayectorias de interacción plausibles (dónde mira el usuario, qué toca, cómo interpreta etiquetas y mensajes) para detectar defectos de usabilidad antes de lanzar un producto. Al ejecutarse localmente sobre Apple Silicon con MLX, elimina la dependencia de APIs en la nube y permite iterar sin coste por token.

Técnicamente se apoya en la arquitectura vision-language de Qwen2.5-VL-7B (transformer multimodal con encoder visual y decoder de lenguaje) congelada en 4 bits, sobre la que se aplican adaptadores `float16` de 154 MB intercambiables en caliente. El entrenamiento combina SFT multimodal, fusión de LoRAs por QR-SVD y optimización on-policy con Dr.GRPO y DAPO. La relevancia actual radica en su enfoque de evaluación sin juez circular (HumanSim-Bench v1.3) y en su ejecución local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL-7B) con adaptadores LoRA sobre base MLX 4-bit |
| Parametros totales | 7B (modelo base) + adaptadores LoRA de rango 32 (154 MB cada uno) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4-bit (MLX); adaptadores en float16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores MLX); base MLX 4-bit |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa imágenes y texto para generar respuestas. Sobre esta base congelada en cuantización 4-bit de MLX se aplican dos adaptadores LoRA independientes de rango 32, alpha 64 y precisión float16. El adaptador de adultos (`adult-v4.5-grpo`) se entrena en varias etapas: SFT multimodal, fusión exacta por QR-SVD de un "LoRA soup" (v4.2) y optimización on-policy con Dr.GRPO más DAPO (40 iteraciones con G=4, es decir, 160 rollouts sobre píxeles). El adaptador infantil (`kids-v3.1-swa`) se obtiene mediante un promedio SWA exacto por QR-SVD (0,45·v3 + 0,55·v3.1) con error de Frobenius nulo, entrenado sobre 341 pantallas de iPad estrictamente disjuntas de edad 7.

La decisión de mantener la base en 4 bits y aplicar los adaptadores en float16 en tiempo de ejecución responde a evitar la penalización por doble recuantización (+0,614 de perplejidad) que se produce al fusionar el adaptador en los pesos 4-bit. Esto permite además intercambiar entre las personas adulta e infantil en milisegundos dentro de un mismo demonio MLX local.

## Capacidades

- Simulación de usuario adulto no técnico a partir de capturas de viewport, sin HTML ni DOM.
- Simulación de niño de 7 años interactuando con una app educativa en iPad.
- Predicción de trayectorias de clics y flujos de interacción (clickstream).
- Detección de defectos de usabilidad y sensibilidad a jerga técnica en etiquetas de interfaz.
- Modelado de sesgo conductual y diferencias de ítems (item-diff) en encuestas o formularios.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Intercambio en caliente entre personas adulta e infantil sobre una misma base.
- Ejecución local en Apple Silicon mediante MLX, sin coste de API en la nube.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Evaluación de usabilidad pre-lanzamiento: el modelo recibe capturas de pantalla de la interfaz y genera predicciones de dónde hará clic un adulto no técnico y qué partes le resultarán confusas, permitiendo detectar defectos antes de publicar.
- Pruebas de accesibilidad cognitiva: al modelar la sensibilidad a jerga técnica (métrica Jargon Δ), se puede medir si las etiquetas de un formulario o menú son comprensibles para usuarios sin formación técnica.
- Diseño de apps infantiles: el adaptador `kids-v3.1-swa` simula la lectura, el uso de pistas y los toques de un niño de 7 años en iPad, útil para validar flujos de apps educativas antes de tests con menores reales.
- Optimización de flujos de onboarding: comparando trayectorias simuladas entre versiones de una pantalla se identifican pasos donde el usuario abandona o se desvía, gracias a las métricas de clickstream y estabilidad de sesión.
- Investigación en HCI y economía del comportamiento: el modelo sirve como sujeto sintético reproducible para estudiar sesgos de decisión y diferencias de respuesta entre adultos e infantes en experimentos controlados.
- Integración en pipelines de CI de diseño: a través del plugin y servidor MLX local del repositorio compañero, se pueden ejecutar suites de simulación automática sobre cada build de la interfaz sin coste de API.
- Generación de datos sintéticos para entrenar clasificadores de usabilidad: las trayectorias y juicios generados pueden etiquetar grandes volúmenes de capturas sin intervención humana.

## Benchmarks y rendimiento

Resultados publicados en HumanSim-Bench v1.3 sobre el mismo hardware Apple Silicon MLX (4-bit):

| Modelo | Adult Red Flags (0) | OOD UX PPL (↓) | Defect F1 (Rec/FPR) | Jargon Δ (↑) | Item-Diff r_s (↑) | Clickstream Lev (↑) | Session AUC (0,50) | Ext. Red Flags / RealUserSim PPL | SimBench Entropy Ratio (~1,0) | Kids Red Flags / Read·Hint·Touch Δ |
|---|---|---|---|---|---|---|---|---|---|---|
| CustomerVLM-v4.5-GRPO / Kids-v3.1 SWA | 0 | 4,96 | 0,91 (83/0%) | +0,758 | +0,802 | 0,639 | 0,545 | 0 / 15,62 (#1) | 1,022 | 0 / +0,88·+1,00·+0,85 |
| CustomerVLM-v4.2 (pre-RL soup) | 0 | 4,88 | 0,80 (67/0%) | +0,875 | +0,844 | 0,569 | 0,686 | 0 / 15,64 | 1,021 | 1 / +0,48·0,00·0,00 |
| ByteDance UI-TARS-1.5-7B | 5 | 9,04 | 0,55 (50/50%) | +0,492 | +0,490 | 0,458 | 0,904 | 1 / 18,71 | 1,105 | 1 / 0,00·+0,30·0,00 |
| H Company Holo1-7B | 8 | 12,71 | 0,29 (17/0%) | 0,000 | +0,071 | 0,319 | 0,917 | 1 / 31,33 | 0,808 | 3 / 0,00·+0,40·0,00 |
| Qwen3-VL-8B-Ins | datos truncados en la información | | | | | | | | | |

## Requisitos de hardware

- Base compartida de aproximadamente 5 GB en cuantización 4-bit más 154 MB por adaptador LoRA.
- Diseñado para Apple Silicon (MLX); requiere chip M-series con memoria unificada suficiente para la base de 7B en 4 bits.
- Cabe en equipos de consumo Apple Silicon con al menos 8-16 GB de memoria unificada, según el resto de carga del sistema.
- Despliegue mediante el servidor MLX local incluido en el repositorio compañero `wildwoodai/customer-simulator-vlm`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CustomerVLM (adult + kids) | 7B + LoRA | no disponible | Simulación de usuario desde píxeles | MIT | Hugging Face + GitHub |
| ByteDance UI-TARS-1.5-7B | 7B | no disponible | Agente GUI | no disponible en la información | Open weights |
| H Company Holo1-7B | 7B | no disponible | VLM para interfaces web | no disponible en la información | Open weights |
| Qwen3-VL-8B-Ins | 8B | no disponible | VLM generalista | no disponible en la información | Open weights |

En HumanSim-Bench v1.3, CustomerVLM obtiene 0 red flags en la pista adulta frente a 5 de UI-TARS y 8 de Holo1, y una perplejidad OOD de 4,96 frente a 9,04 y 12,71 respectivamente. En la pista infantil, CustomerVLM registra 0 red flags y deltas positivos en lectura, pistas y toques, mientras que UI-TARS y Holo1 muestran 1 y 3 red flags.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se documenta soporte para otros idiomas.
- Las personas simuladas son aproximaciones estadísticas, no sustitutos de pruebas con usuarios reales; pueden reproducir sesgos presentes en los datos de entrenamiento.
- Riesgo de alucinación en la interpretación de elementos de interfaz poco comunes o fuera de distribución.
- El adaptador infantil se limita a niños de 7 años en iPad con apps educativas; no generaliza a otras edades ni plataformas.
- Dependencia de MLX y Apple Silicon: no hay pesos GGUF ni soporte documentado para GPUs NVIDIA u otros backends.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-VL conserva su propia licencia, que debe verificarse por separado.
- Los benchmarks provienen de HumanSim-Bench, un conjunto diseñado por los propios autores; conviene contrastar con evaluaciones independientes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/wildwoodai/customer-simulator-vlm
- Repositorio GitHub (plugin, servidor MLX, driver iOS/iPadOS): https://github.com/wildwoodai/customer-simulator-vlm
- Dataset HumanSim-Bench v1.3: https://huggingface.co/datasets/wildwoodai/humansim-bench
- Repositorio GitHub del benchmark: https://github.com/wildwoodai/humansim-bench
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-VL-7B-Instruct-4bit
- MLX (framework de Apple): https://github.com/ml-explore/mlx
