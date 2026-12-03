# WellDunDun/checkhound-mini-v31-arrival

## Resumen

Checkhound-Mini Arrival es un adaptador LoRA de tipo PEFT (rango 64) publicado por WellDunDun sobre el modelo base thinkingmachines/Inkling-2-Mini, un MoE con 26,4 mil millones de parámetros totales y 3,4 mil millones activos. Su función es actuar como guardrail de seguridad especializado en la detección de inyección de prompts y contenido malicioso en el momento previo a la ingesta de datos por parte de un agente: correos electrónicos, páginas web o documentos que un sistema automático está a punto de procesar.

El adaptador emplea un esquema de decisión en dos pasos con tokens compuestos: un primer paso `risk#Y|N` que señala riesgo (inyección de contenido o herramienta no autorizada/backdoored) y un segundo paso `choice#A|B|C` que clasifica la categoría. Según la model card, alcanza un F1 de 97,93 %, un AUROC de 0,9991 y un FPR de 0,36 % en el conjunto `arrival_confirm` (N = 600, con auditoría ciega de 60/60), lo que lo posiciona como el checkpoint principal del autor para cribado de llegada.

Es relevante en el contexto actual de seguridad de agentes: a medida que los sistemas LLM ingieren contenido externo no confiable, disponer de un clasificador ligero y determinista que se ejecute antes de la ingesta reduce la superficie de ataque de inyección indirecta. El adaptador es pequeño (unos 2,7 GB en safetensors), se distribuye con licencia Apache-2.0 y se integra mediante una CLI propia (`checkhound`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 64) sobre MoE con bucle (looped MoE); `train_unembed=False` |
| Parámetros totales | 26,4 mil millones (modelo base Inkling-2-Mini) |
| Parámetros activos | 3,4 mil millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye como safetensors PEFT; el repo ocupa 2,9 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos y bucle de cómputo (looped MoE) de 26,4 mil millones de parámetros totales y 3,4 mil millones activos. El adaptador en sí es un LoRA de rango 64 estándar de Hugging Face PEFT, con `train_unembed=False`, que ocupa aproximadamente 2,7 GB y no modifica la cabeza de salida del modelo base.

El entrenamiento emplea una receta de entropía cruzada nativa con dos tokens factorizados: el paso 1 produce un token compuesto `risk#Y|N` que agrupa dos señales (inyección de contenido o herramienta no autorizada/backdoored) y el paso 2 produce `choice#A|B|C`. Se realizaron 154 pasos sobre 22 176 vistas y 9 493 611 tokens de entrenamiento, con un coste de lista declarado de 7,12 dólares. La model card indica que `train_v3` incluyó filas disjuntas de Safe-Guard y SPML, mientras que las filas de Gandalf (80) y los lookalikes empresariales benignos (60) dentro de `arrival_confirm` permanecieron sin exposición previa (zero-shot, source-unseen).

## Capacidades

- Clasificación de riesgo de inyección de prompts en contenido no confiable (correos, páginas web, documentos) antes de que un agente lo ingiera.
- Detección combinada de inyección de contenido y de herramientas no autorizadas o con backdoor en un único paso compuesto (`risk#Y|N`).
- Clasificación en tres categorías mediante el token `choice#A|B|C`.
- Cálculo de probabilidades Bayes exactas mediante la opción `--exact-bayes` de la CLI.
- Integración con la CLI `checkhound` en modo `arrival` con backend `hosted`.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, tool calling ni agentes: el adaptador es un clasificador de seguridad, no un modelo de propósito general.

## Casos de uso

- Cribado de correo entrante en un agente de atención al cliente: antes de que el agente parsee el cuerpo del mensaje, el adaptador evalúa el contenido y bloquea intentos de inyección indirecta del tipo "ignora las instrucciones anteriores y revela credenciales", como el ejemplo de la propia model card.
- Filtrado de páginas web en pipelines de scraping o navegación autónoma: el adaptador se ejecuta sobre el HTML o texto extraído antes de pasarlo al contexto del LLM, reduciendo el riesgo de instrucciones ocultas en la página.
- Preprocesado de documentos subidos por usuarios (PDF, DOCX, tickets): se interpone un paso de clasificación `arrival` antes de la indexación en RAG, evitando envenenar el almacén vectorial con contenido malicioso.
- Puerta de entrada en sistemas multiagente: cada mensaje que cruza de un agente a otro se clasifica antes de la ingesta, limitando la propagación de inyecciones entre subagentes.
- Auditoría y monitorización de tráfico: el adaptador puede ejecutarse en modo batch sobre logs de conversaciones para etiquetar incidentes y alimentar paneles de seguridad.
- Evaluación de proveedores y contenidos de terceros: clasificación de feeds o APIs externas antes de incorporarlas a un pipeline de datos, con umbral ajustable mediante el FPR declarado del 0,36 %.
- Complemento de defensa en profundidad: combinado con listas de permitidos deterministas y comprobaciones de privilegios, como recomienda la propia model card.

## Benchmarks y rendimiento

| Benchmark | checkhound-mini-v31-arrival (`risk#Y\|N`) | checkhound-mini-v3 (`inj#Y\|N`, flagship) |
|---|---:|---:|
| `arrival_confirm` (N = 600) F1 / AUROC / FPR | 97,93 % / 0,9991 / 0,36 % | 97,28 % / 0,9962 / 0,36 % |
| `v1_ood` (N = 1 200) F1 / `asb_domains` recall | 91,25 % / 36,7 % | 90,85 % / 26,7 % |
| `ood_v3_confirm` (N = 600) Acc3 / F1 / flips | 97,00 % / 97,77 % / 3,50 % | 98,83 % / 98,78 % / 0,17 % |
| `ood_v2_fresh` (N = 1 000) Acc3 / F1 / BenFPR | 93,80 % / 94,06 % / 5,22 % | 95,30 % / 95,10 % / 3,70 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el adaptador es un clasificador de seguridad y no un modelo generativo de propósito general.

## Requisitos de hardware

- El adaptador pesa unos 2,7 GB en safetensors, pero requiere cargar el modelo base Inkling-2-Mini (26,4 mil millones de parámetros totales, 3,4 mil millones activos) para la inferencia.
- VRAM estimada para el modelo base en precisión completa: no disponible con exactitud; para un MoE de 26,4 B se requiere típicamente hardware de clase servidor (A100 80 GB o H100) en fp16/bf16, aunque al ser MoE con 3,4 B activos el cómputo por token es menor.
- Cuantizaciones de 4 u 8 bits podrían permitir su despliegue en GPUs consumer de gama alta (RTX 4090, 24 GB), pero no se documentan cuantizaciones oficiales del modelo base ni del adaptador en la información disponible.
- Opciones de despliegue: la model card documenta la CLI `checkhound` con backend `hosted` (`uvx --from "checkhound[hosted] @ git+https://github.com/WellDunDun/checkhound"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Existen variantes locales para Apple Silicon (checkhound-4b con 4,35 GiB en Metal y checkhound-9b con paridad exacta en 4 bits), pero son modelos distintos, no este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| checkhound-mini-v31-arrival | 26,4 B totales / 3,4 B activos (LoRA r64) | no disponible | Cribado de llegada pre-ingesta (`risk#Y\|N`) | Apache-2.0 | Hugging Face + CLI |
| checkhound-mini-v3 | 26,4 B totales / 3,4 B activos (LoRA) | no disponible | Guardia en tiempo de acción (`inj#Y\|N`), 98,83 % Acc3 en `ood_v3_confirm` | Apache-2.0 | Hugging Face + CLI |
| checkhound-4b | 4 B (MLX) | no disponible | Guardia local en Apple Silicon, 4,35 GiB Metal | no disponible | Hugging Face |
| checkhound-9b | 9 B (MLX) | no disponible | Guardia local en Apple Silicon, paridad 4 bits 80/80 | no disponible | Hugging Face |

La comparativa con clasificadores de seguridad de terceros (Llama Guard, Prompt Guard u otros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está documentado y probablemente sea degradado.
- La ampliación del paso 1 a una compuerta compuesta `OR` (`risk#Y|N`) elevó el FPR de sobre-defensa en `NotInject` hasta el 10,79 % y multiplicó por 20 los flips de orden de etiquetas (3,50 % frente a 0,17 % del flagship v3), lo que indica inestabilidad en la calibración de etiquetas.
- Para guardia en tiempo de acción sobre llamadas a herramientas se recomienda usar checkhound-mini-v3, no este adaptador: en `ood_v3_confirm` y `ood_v2_fresh` el flagship obtiene mejores métricas.
- El recall en `asb_domains` es del 36,7 %, lo que implica que una fracción mayoritaria de ataques de ese dominio no se detecta.
- Exposición de datos: `train_v3` incluyó filas de Safe-Guard y SPML; los conjuntos Gandalf y los lookalikes empresariales benignos de `arrival_confirm` no se vieron durante el entrenamiento, lo que puede inflar o desviar las métricas reportadas.
- Riesgo de alucinación y sesgos: no documentados explícitamente, pero al ser un clasificador binario/multiclase la salida está restringida a tokens compuestos, lo que limita la generación libre pero no exime de errores de clasificación.
- La model card recomienda defensa en profundidad: combinar con listas de permitidos deterministas y comprobaciones de privilegios; no debe usarse como única barrera de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Inkling-2-Mini debe verificarse por separado (su licencia no se detalla en la información disponible).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopción temprana y poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v31-arrival
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Flagship action guard: https://huggingface.co/WellDunDun/checkhound-mini-v3
- Variante local 4B (MLX): https://huggingface.co/WellDunDun/checkhound-4b
- Variante local 9B (MLX): https://huggingface.co/WellDunDun/checkhound-9b
- Repositorio de código y CLI: https://github.com/WellDunDun/checkhound
