# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de ALFWorld (TextWorld, entorno de tareas domesticas en texto). Lo publica el autor `patrickamadeus` como parte del proyecto `imagined-experience` (rama `repro/srreal`, run `srralfiwm`, brazo `IWM`). El modelo esta especializado en modelado de mundo y aprendizaje por imitacion para agentes textuales: predice la siguiente observacion a partir de un estado y una accion, y ejecuta trayectorias expertas en ALFWorld.

El entrenamiento se divide en dos etapas: una primera de 5.299 pasos sobre 84.780 filas de world-model (transiciones `(estado, accion) -> siguiente observacion real`, combinando transiciones expertas y alternativas generadas por Llama-3.2-3B-Instruct con su resultado real), y una segunda de imitacion sobre 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El checkpoint publicado corresponde al paso 1.500 de los 5.234 programados en la segunda etapa, es decir, un snapshot a mitad de calendario (1,12 epocas sobre las filas expertas).

Es relevante porque documenta de forma reproducible un pipeline de SFT con LlamaFactory sobre un modelo de 3,6B para agentes textuales, con resultados medidos en ALFWorld (72,7% de exito en 128 episodios del split `seen`). No es un modelo de proposito general: es una instantanea experimental de investigacion con 25 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (~3,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base Llama-3.2-3B-Instruct) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

Arquitectura Llama 3.2 de 3,6B parametros en configuracion decoder-only con atencion causal estandar. El ajuste es un full fine-tune (no LoRA) realizado con LlamaFactory SFT, learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima 4.096 tokens y semilla 0. El estado del optimizador no se publica; solo los pesos, junto con `resume/` que contiene la configuracion exacta, hashes del dataset y commit de git.

La etapa 1 (`WM.5299.5299`) entrena modelado de mundo sobre 84.780 filas: pares `(estado, accion)` mapeados a la siguiente observacion real, mezclando transiciones expertas con alternativas propuestas por Llama-3.2-3B-Instruct y sus resultados reales. Se ejecutan 5.299 pasos de batch efectivo 16, lo que equivale a 1,00 epoca. La etapa 2 (`IL.1500.5234`) parte de los pesos de la etapa 1 y entrena imitacion sobre 21.335 filas expertas de `osunlp/early-experience`; el checkpoint publicado es el paso 1.500 de un calendario de 5.234 pasos (1,12 epocas), por lo que no es un modelo convergido sino una instantanea intermedia.

## Capacidades

- Generacion de texto en formato de observaciones y acciones para entornos TextWorld/ALFWorld.
- Modelado de mundo: prediccion de la siguiente observacion dado un estado y una accion.
- Aprendizaje por imitacion: reproduccion de trayectorias expertas en tareas domesticas textuales.
- Razonamiento multi-paso para planificacion de acciones en episodios de hasta 50 pasos.
- Capacidad base de Llama-3.2-3B-Instruct heredada (generacion, codigo, matematicas basicas), aunque degradada por el ajuste especifico.
- Soporte de tool calling: no disponible de forma explicita en la model card.
- Capacidades multilingues: no documentadas; el entrenamiento es en ingles (ALFWorld).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de agentes textuales en ALFWorld: el modelo se usa como politica para resolver tareas domesticas en texto (buscar objetos, encender electrodomesticos, limpiar) con un limite de 50 pasos por episodio, tal como en la evaluacion reportada (72,7% de exito en el split `seen`).
- Investigacion en model-based RL y world models: permite simular transiciones `(estado, accion) -> siguiente observacion` para generar datos sinteticos o planificar por rollout interno sin ejecutar el entorno real.
- Generacion de datos de entrenamiento para agentes: a partir de estados y acciones candidatas, el modelo produce observaciones plausibles que pueden filtrarse contra el simulador para ampliar datasets de imitacion.
- Reproduccion de experimentos: el checkpoint permite retomar exactamente la etapa 2 desde el paso 1.500 usando la configuracion de `resume/`, util para validar resultados de la rama `repro/srreal`.
- Baseline para comparativas de SFT en agentes: sirve como referencia cuantitativa (72,7% en `seen`, 128 episodios, temperatura 0,4) frente a otros ajustes del mismo base.
- Estudio de olvido catastrofico: al ser un full fine-tune sobre un dominio estrecho, es un caso de analisis de cuanto se degradan las capacidades generales de Llama-3.2-3B-Instruct tras el ajuste.
- Prototipado de entornos TextWorld personalizados: el modelo puede adaptarse con nuevas filas de world-model siguiendo el mismo esquema de dos etapas documentado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| ALFWorld (`seen`) | Tasa de exito | 72,7 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en update 1500 de 5234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: ~7,2 GB solo de pesos, mas cache KV y activaciones; en la practica 10-12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion 4-bit (no publicada, pero aplicable a Llama-3.2-3B): ~2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para entrenamiento o inferencia con batch alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090/3090/4080 en bf16 y en GPUs de 8 GB con cuantizacion 4-bit (habria que convertir los pesos, no se distribuyen GGUF).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF; el repo solo contiene safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| patrickamadeus/alfworld_Llama-3.2-3B_IWMreal (este) | 3,6B | 4.096 | 72,7% exito (`seen`, 128 episodios) | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (configurado 4.096 en este ajuste) | no disponible | llama3.2 | Hugging Face, ampliamente usado |
| Otros ajustes de agentes sobre Llama-3.2-3B | ~3,6B | 4.096-128K | no disponible | llama3.2 | multiples en el Hub |

La comparativa con alternativas concretas de la misma tarea (agentes ALFWorld) no esta disponible en la informacion proporcionada; el unico punto de referencia cuantitativo es el resultado propio del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.234 en la etapa 2), no un modelo convergido; el rendimiento puede mejorar o degradarse al completar el calendario.
- Especializacion estrecha: el ajuste sobre ALFWorld/TextWorld degrada previsiblemente las capacidades generales del base Llama-3.2-3B-Instruct.
- Entrenado exclusivamente en ingles (ALFWorld); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en la prediccion de observaciones del world-model: el modelo puede generar transiciones plausibles pero incorrectas respecto al simulador real.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribucion, politica de uso aceptable, umbral de 700M de usuarios mensuales para licencia adicional); conviene revisar los terminos antes de produccion.
- No se publica estado del optimizador ni pesos en formatos cuantizados; el despliegue en llama.cpp/Ollama requiere conversion manual.
- Sin datos de sesgos, evaluaciones de seguridad ni pruebas multilingues.
- Uso experimental: 25 descargas y 0 likes, sin mantenimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
