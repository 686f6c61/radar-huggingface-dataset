# preconquer/computer-use-2b-v1

## Resumen

`preconquer/computer-use-2b-v1` es un modelo de decision para uso de ordenador (computer-use) de tipo "system-one": dado un objetivo en lenguaje natural y una captura de pantalla, selecciona la accion o el elemento de interfaz correcto. Lo desarrolla el usuario de Hugging Face `preconquer` y deriva de `vllm-sr/d3.1-nano`, a su vez basado en `Qwen/Qwen3.5-2B`, con 24 capas y una arquitectura hibrida de Gated DeltaNet, atencion completa y codificador de vision.

El modelo parte de los pesos BF16 originales y aplica un LoRA de rango 16 fusionado en las 24 capas de texto tras una epoca de entrenamiento, mediante el motor de ajuste en Rust `sicu` ("Self-Improving Computer Use"). El codificador de vision y la cabeza de lectura conservan los pesos originales. El resultado es un modelo de 2.213.241.664 parametros (~2,2 B) con licencia Apache 2.0 y pipeline `image-text-to-text`.

Su relevancia actual radica en que ofrece un modelo pequeno (2 B) especializado en seleccion de acciones de interfaz, con resultados publicados en siete benchmarks de computer-use (ScreenSpot-v2, ScreenSpot-Pro, OSWorld-G, Mind2Web, UI-Vision, VenusBench-GD y OmniAct) y una mejora medible frente a su modelo base y frente a `VLX-Decide-2B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas de texto con Gated DeltaNet + atencion completa, mas codificador de vision (base `Qwen/Qwen3.5-2B` via `vllm-sr/d3.1-nano`) |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (esquema de tensores original de d3.1-nano) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con 24 capas de texto que combinan Gated DeltaNet (atencion lineal recurrente) y atencion completa, acompanado de un codificador de vision y una cabeza de lectura (readout) que produce la decision sobre los candidatos. El modelo base es `vllm-sr/d3.1-nano`, derivado de `Qwen/Qwen3.5-2B`.

El ajuste se realizo con el motor en Rust `sicu` (Self-Improving Computer Use), que combina fine-tuning clasico y "weight-space programming". En concreto, se aplico un LoRA de rango 16 sobre las 24 capas de texto durante una epoca y se fusiono en `model.safetensors`; el codificador de vision y la cabeza de lectura mantienen los pesos originales. El autor indica que el checkpoint LoRA no supero la puerta de validacion de entrenamiento (la precision en holdout bajo de 85,94 % a 83,85 % y OmniAct de 95,31 % a 78,12 %), y que con instrucciones intercambiadas el modelo sigue eligiendo el objetivo original el 37,52 % de las veces, 16,09 puntos por encima del base (21,43 %). Por tanto, parte de la ganancia en el split de confirmacion podria provenir de senales distintas de la instruccion. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Seleccion de acciones y elementos de interfaz a partir de una captura de pantalla y una instruccion en lenguaje natural (computer-use, pipeline `image-text-to-text`).
- Evaluacion de candidatos multiples: el modelo puede puntuar un conjunto de acciones candidatas y elegir la mejor, lo que permite procedimientos de verificacion por shortlist o verificacion exhaustiva.
- Razonamiento de un solo paso ("system-one"): orientado a decisiones rapidas de baja latencia, no a cadenas de razonamiento largas.
- Procesamiento multimodal de imagen y texto (codificador de vision integrado).
- Compatibilidad con `transformers` y con el esquema de tensores original de `d3.1-nano`; etiquetado como `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible; el modelo esta disenado como selector de accion puntual, no como planificador.
- Capacidades multilingues: no disponible.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio y navegador: dado un objetivo ("abrir el panel de facturacion") y una captura, el modelo devuelve el elemento o accion a ejecutar; su tamano de 2 B permite ejecutarlo en local junto al agente que controla raton y teclado.
- Agentes de computer-use con verificacion por shortlist: para tareas criticas se pueden generar varios candidatos y pedir al modelo que los verifique; el autor reporta 88,00 % de Macro Avg (7) con este procedimiento frente a 72,19 % en una sola pasada.
- Testing de interfaces y QA visual: el modelo puede comprobar si un elemento descrito existe en una captura y donde esta, util en pipelines de regresion de UI.
- Investigacion en weight-space programming: al publicarse con el motor `sicu` y los informes de comparacion, sirve como referencia reproducible para estudiar edicion de pesos frente a fine-tuning clasico en modelos pequenos.
- Asistente de accesibilidad: traducir instrucciones habladas o escritas en coordenadas o elementos clicables sobre la pantalla para usuarios con dificultades motoras.
- Enrutado de acciones en entornos simulados (OSWorld, Mind2Web): integrar el modelo como policy de bajo nivel en benchmarks de agentes de escritorio, donde el autor reporta 96,7 % en Mind2Web con verificacion exhaustiva.
- Clasificacion de intencion sobre pantalla en soporte remoto: identificar que control debe pulsar un operador a partir de una captura y una descripcion del cliente.

## Benchmarks y rendimiento

Precision de seleccion multiple-choice sobre un split de confirmacion independiente de imagenes (1.050 muestras, 150 por benchmark). Es Macro Avg (7) con intervalo de confianza de Wilson al 95 %. No es la metrica oficial de cada benchmark y no es comparable con el SOTA de leaderboards.

| Modelo | Una pasada | Verificacion por shortlist | Todos los candidatos verificados |
|---|---:|---:|---:|
| VLX-Decide-2B | 68,86 % [66,0; 71,6] | 84,48 % [82,2; 86,5] | 89,24 % [87,2; 91,0] |
| d3.1-nano (base) | 55,71 % [52,7; 58,7] | 84,67 % [82,4; 86,7] | 86,57 % [84,4; 88,5] |
| computer-use-2b-v1 | 72,19 % [69,4; 74,8] | 88,00 % [85,9; 89,8] | 92,86 % [91,1; 94,3] |

Desglose por benchmark (una pasada, %):

| Modelo | ScreenSpot-v2 | ScreenSpot-Pro | OSWorld-G | Mind2Web | UI-Vision* | VenusBench-GD* | OmniAct* | Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VLX-Decide-2B | 80,0 | 57,3 | 76,0 | 78,7 | 57,3 | 74,7 | 58,0 | 68,9 |
| d3.1-nano (base) | 68,0 | 42,0 | 65,3 | 68,0 | 38,7 | 57,3 | 50,7 | 55,7 |
| computer-use-2b-v1 | 82,0 | 67,3 | 80,0 | 88,7 | 59,3 | 68,0 | 60,0 | 72,2 |

Con todos los candidatos verificados, el modelo obtiene 92,86 % de media y supera a VLX-Decide-2B en 3,62 puntos (30 perdidos / 68 ganados, McNemar exacto p = 0,0002). En el subconjunto holdout (UI-Vision, VenusBench-GD, OmniAct), computer-use-2b-v1 alcanza 89,78 % con verificacion exhaustiva frente a 85,56 % de VLX-Decide-2B y 82,89 % del base.

Frente a d3.1-nano en las mismas preguntas: +16,48 pp en una pasada (p < 0,0001), +3,33 pp con shortlist (p = 0,0046) y +6,29 pp con verificacion exhaustiva (p < 0,0001).

Coste por pregunta (latencia media):

| Procedimiento | Pasadas medias | Latencia media |
|---|---:|---:|
| Una pasada | 1,00 | 509–526 ms |
| Verificacion por shortlist | 2,74–4,14 | 849–1166 ms |
| Todos los candidatos verificados | 8,85 | 1788–2195 ms |

\* Benchmarks holdout, nunca usados para ajustar los pesos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,4 GB solo para pesos (2,2 B parametros x 2 bytes), mas overhead de activaciones y del codificador de vision; en la practica, entre 6 y 8 GB en BF16 para inferencia con imagenes.
- GPU recomendadas: A100, H100 o L40S para servicio de alto throughput; RTX 4090 o RTX A6000 para desarrollo y despliegue en un solo nodo.
- GPU de consumo: cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070) en BF16 o con cuantizacion; no se han publicado pesos GGUF ni cuantizados oficiales, por lo que habria que generarlos.
- Opciones de despliegue: `transformers` (libreria declarada, con `custom_code`), servidores compatibles con endpoints de Hugging Face; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: el autor reporta 509-526 ms por pregunta en una pasada, 849-1166 ms con verificacion por shortlist y 1788-2195 ms con verificacion exhaustiva (8,85 pasadas de media). No se especifica el hardware usado ni el throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro Avg una pasada | Macro Avg verificacion exhaustiva | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| computer-use-2b-v1 | ~2,2 B | no disponible | 72,19 % | 92,86 % | Apache 2.0 | Hugging Face |
| VLX-Decide-2B | no disponible | no disponible | 68,86 % | 89,24 % | no disponible | no disponible en la informacion |
| d3.1-nano (base) | ~2,2 B | no disponible | 55,71 % | 86,57 % | Apache 2.0 | Hugging Face |

La comparativa se limita a los dos modelos medidos por el autor en el mismo split; no hay datos de contexto ni de licencia de VLX-Decide-2B en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint LoRA no supero la puerta de validacion de entrenamiento: la precision en holdout cayo de 85,94 % a 83,85 % y OmniAct de 95,31 % a 78,12 %.
- Con instrucciones intercambiadas, el modelo elige el objetivo original el 37,52 % de las veces (16,09 puntos por encima del base), lo que sugiere sesgo hacia senales visuales o de posicion en lugar de la instruccion.
- Los resultados publicados son de seleccion multiple-choice sobre un split propio, no las metricas oficiales de los benchmarks; no son comparables con el SOTA de leaderboards.
- GUI-360 no esta incluido en el split de confirmacion porque sus muestras carecen de capturas reales.
- No se dispone de informacion sobre sesgos demograficos, idiomas soportados, longitud de contexto ni comportamiento fuera del dominio de interfaces.
- El repo ocupa 22,2 GB para 2,2 B parametros, lo que indica la presencia de artefactos adicionales (checkpoints, informes) mas alla de los pesos finales.
- Es un modelo "system-one" de decision puntual: no esta pensado para planificacion multi-paso ni para razonamiento largo, y no hay evidencia de soporte de tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `vllm-sr/d3.1-nano` y `Qwen/Qwen3.5-2B` imponen sus propios terminos que conviene verificar antes de produccion.
- Riesgo de alucinacion en la seleccion de elementos: al tratarse de una tarea de clasificacion sobre candidatos, el modelo puede elegir un candidato incorrecto con alta confianza; se recomienda verificacion por shortlist o exhaustiva en tareas criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/preconquer/computer-use-2b-v1
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Repositorio GitHub: https://github.com/gogoymh/self-improving-computer-use
- Licencia: https://huggingface.co/preconquer/computer-use-2b-v1/blob/main/LICENSE
- Informes citados en la model card: `reports/lora-v1-report.json`, `reports/wsp-v2-report.json`, `reports/split-manifest-v2.json` (en el repositorio GitHub)
