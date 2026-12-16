# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el benchmark ALFWorld, publicado por el usuario patrickamadeus. El modelo forma parte de un experimento de investigación sobre agentes con modelo del mundo (IWM, *imagined world model*) en el que se entrena al modelo en dos fases: primero con transiciones (estado, acción) -> siguiente observación y después con trayectorias expertas de ALFWorld.

Los pesos corresponden al paso 5.000 de un calendario de 5.234 pasos de la segunda fase, por lo que es una instantánea intermedia y no el modelo final del entrenamiento. El objetivo es resolver tareas domésticas de ALFWorld (TextWorld) mediante razonamiento multi-paso y ejecución de acciones en un entorno textual.

Su relevancia es acotada: se trata de un artefacto de investigación con 30 descargas y sin métricas publicadas fuera del propio autor, útil para reproducir el experimento o como punto de partida para tareas de agentes en entornos textuales, no como modelo generalista de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizable a GGUF/AWQ/GPTQ mediante herramientas estándar) |
| Idiomas soportados | No disponibles (heredados de Llama-3.2-3B-Instruct: inglés principalmente, con soporte multilingüe oficial de 8 idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 5.000 de 5.234 (instantánea intermedia) |

## Arquitectura y entrenamiento

Arquitectura Llama 3.2 de 3B parámetros, transformer decoder-only con atención por grupos (GQA) y RoPE, inicializada desde `meta-llama/Llama-3.2-3B-Instruct`. El ajuste es completo (no LoRA) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas secuenciales:

- **Etapa 1 (modelo del mundo, WM.3719.3719):** 59.495 filas de transiciones (estado, acción) -> siguiente observación, compuestas por transiciones expertas con la observación real y por alternativas propuestas por Llama-3.2-3B-Instruct con el resultado que devolvió el entorno real. Una época completa (3.719 pasos con batch efectivo de 16).
- **Etapa 2 (imitación de experto, IL.5000.5234):** 21.335 filas expertas liberadas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El checkpoint publicado es el paso 5.000 de 5.234 (3,75 épocas), es decir, una instantánea a mitad de calendario.

El estado del optimizador no se publica; el directorio `resume/` del repositorio contiene la configuración exacta, hashes del dataset y el commit de git. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes en entornos textuales.
- Ejecución de acciones en ALFWorld (tareas domésticas de TextWorld): navegación, manipulación de objetos, lectura de observaciones.
- Modelado del mundo: predicción de la siguiente observación dado un estado y una acción (capacidad entrenada explícitamente en la etapa 1).
- Razonamiento de tipo cadena de pensamiento heredado de Llama-3.2-3B-Instruct.
- Capacidades multilingües heredadas del modelo base (no verificadas tras el fine-tune).
- No se documenta soporte de tool calling, function calling ni visión en esta ficha; el modelo base Llama-3.2-3B-Instruct sí soporta tool calling, pero el fine-tune puede haber degradado esa capacidad.

## Casos de uso

- **Investigación en agentes con modelo del mundo:** usar el checkpoint para reproducir el experimento de imaginación de transiciones en ALFWorld y comparar la etapa WM frente a la etapa IL.
- **Evaluación de planificación en entornos textuales:** ejecutar episodios de ALFWorld con 50 pasos y temperatura 0.4, tal como reporta el autor, para medir la tasa de éxito en el split *seen*.
- **Generación de datos sintéticos de transiciones:** emplear el modelo para proponer acciones alternativas y predecir la siguiente observación, ampliando conjuntos de entrenamiento de agentes.
- **Punto de partida para fine-tune específico de tareas domésticas:** al ser un full fine-tune sobre Llama-3.2-3B-Instruct, sirve como inicialización para dominios similares (WebShop, BabyAI, entornos TextWorld).
- **Estudio de olvido catastrófico:** comparar el rendimiento del modelo base frente a este checkpoint en tareas generales para cuantificar la degradación tras el SFT en un dominio estrecho.
- **Prototipado de agentes en local:** con 3,6 B parámetros y cuantización a 4 bits cabe en GPUs de consumo (RTX 3060 12 GB, RTX 4090) para experimentos de bajo coste.
- **Análisis de checkpoints intermedios:** el paso 5.000 de 5.234 permite estudiar la curva de aprendizaje y la estabilidad del entrenamiento en la etapa de imitación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 81,2 % | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4; pesos en el paso 5.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No hay comparación con otros modelos en la model card.

## Requisitos de hardware

- **VRAM para inferencia en bf16/fp16:** aproximadamente 7,2 GB de pesos más overhead de contexto (KV cache), en torno a 8-9 GB para 4.096 tokens.
- **VRAM en cuantización 8 bits:** ~4 GB; en 4 bits (GGUF Q4_K_M, AWQ, GPTQ): ~2,5-3 GB.
- **GPU recomendadas:** A100 40/80 GB, H100, L40S para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090, RTX 4080 para inferencia en bf16; RTX 3060 12 GB o RTX 4060 Ti 16 GB en cuantización 4 bits.
- **Cabe en GPU de consumo:** sí, en RTX 3060 12 GB o superiores con cuantización; en bf16 requiere al menos 12 GB.
- **Opciones de despliegue:** vLLM, TGI, llama.cpp, Ollama (convirtiendo a GGUF), transformers con `AutoModelForCausalLM`.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMrealshared) | 3,6 B | 4.096 (entrenamiento) / 128.000 (base) | 81,2 % (seen, 128 episodios) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | No disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de la literatura (p. ej. BUTLER, ReAct con LLM grandes) | Variable | Variable | No disponible en la información | Variable | Papers |

No se dispone de datos comparativos adicionales en la información proporcionada. La comparación directa con el modelo base no es posible porque el autor no publica la tasa de éxito de Llama-3.2-3B-Instruct sin fine-tune en ALFWorld.

## Limitaciones y advertencias

- **Checkpoint intermedio:** los pesos corresponden al paso 5.000 de 5.234; no es el modelo final del entrenamiento y puede presentar inestabilidad respecto al checkpoint final.
- **Dominio muy estrecho:** entrenado exclusivamente en ALFWorld (tareas domésticas de TextWorld); el rendimiento fuera de ese dominio no está evaluado y probablemente sea inferior al del modelo base.
- **Riesgo de olvido catastrófico:** el full fine-tune sobre 21.335 filas expertas puede degradar capacidades generales (código, matemáticas, tool calling) heredadas de Llama-3.2-3B-Instruct.
- **Riesgo de alucinación:** sin datos de evaluación fuera de ALFWorld; en entornos textuales el modelo puede inventar observaciones o acciones no válidas.
- **Sesgos:** no documentados por el autor; hereda los sesgos de Llama-3.2-3B-Instruct y del dataset ALFWorld.
- **Idiomas:** no verificados tras el fine-tune; el entrenamiento se realizó sobre datos en inglés.
- **Licencia:** Llama 3.2 Community License; el uso comercial está permitido con condiciones (atribución, límite de 700 millones de usuarios mensuales, políticas de uso aceptable). Requiere aceptar la licencia de Llama.
- **Reproducibilidad:** el estado del optimizador no se publica; solo se incluyen configuración, hashes y commit en `resume/`. La reproducibilidad exacta del entrenamiento no está garantizada.
- **Soporte comunitario:** 30 descargas y 0 likes; sin issues ni discusiones documentadas.
- **Pipeline no definido:** el campo `pipeline` del Hub está vacío; el uso previsto debe inferirse del nombre y la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.5000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Benchmark ALFWorld: https://alfworld.github.io/
