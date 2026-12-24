# shafire/QuantumAI

## Resumen
QuantumAI es un adaptador LoRA de rango 16 (alpha 32) para el modelo base meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario shafire en Hugging Face. No es un modelo independiente: el repositorio contiene los pesos del adaptador entrenado sobre daños conversacionales propios del autor, junto con copias sin modificar de los cuatro shards originales del modelo base. El autor lo describe como un experimento de entrenamiento conversacional centrado en matemáticas cuánticas y la denominada "Probability of Goodness".

Con 66 descargas y 1 like desde septiembre de 2024, se trata de un proyecto comunitario de experimentación personal, no de un modelo de producción. Su relevancia práctica es limitada: sirve como ejemplo reproducible de cómo publicar y desplegar un adaptador LoRA en formato GGUF sobre Llama 3.1 8B, pero no aporta mejoras verificadas frente al modelo base. El propio autor reconoce que no hay tests independientes de calidad ética ni de ventaja cuántica.

El modelo hereda del base Llama 3.1 8B una arquitectura transformer decoder-only de 8 mil millones de parámetros y 131.072 tokens de contexto, con licencia heredada de Llama 3.1 Community License y soporte exclusivo de inglés revelado por sus etiquetas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B); adaptador LoRA de rango 16 y alpha 32 sobre el base |
| Parámetros totales | 8B en el base (16.060.522.496 bytes en safetensors); adaptador LoRA no cuantificado en número |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en el base (heredado de Llama 3.1 8B) |
| Tipos de cuantización | F16 para el adaptador en GGUF; el base admite las cuantizaciones estándar de llama.cpp (Q4_K_M sugerida por el autor) |
| Idiomas soportados | Inglés (según tags del modelo) |
| Licencia | Other (Llama 3.1 Community License heredada) |
| Formato de pesos | safetensors (PEFT y shards completos), GGUF (adapter LoRA F16: `Llama-QuantumAI-LoRA-F16.gguf`, 0,08 GB) |

## Arquitectura y entrenamiento
El adaptador se entrenó como LoRA de rango 16 y alpha 32 empleando AutoTrain de Hugging Face sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Los cuatro shards safetensors incluidos en el repositorio son idénticos (validados por SHA-256) a los publicados por Meta; la fine-tuning real reside exclusivamente en `adapter_model.safetensors`. No se dispone del número de tokens ni de la composición del dataset de entrenamiento.

El autor documenta una perdida de entrenamiento de 1,74 y hace referencia a un proyecto propio ("TalkToAI y ResearchForum.Online") sobre "quantum mathematics" y "Probability of Goodness". No hay información sobre RLHF, DPO, evaluación matemática formal ni verificación independiente. La conversión del adaptador a GGUF para llama.cpp fue validada comprobando que los 448 tensores convertidos coinciden con los originales tras redondear a F16 y aplicar la reordenación de query/key de llama.cpp.

## Capacidades
- Generación de texto en inglés con capacidad conversacional (heredadas del base Llama 3.1 8B Instruct).
- Razonamiento y generación de código en nivel comparable al modelo base, sin mejora verificada tras el adaptador.
- Soporte multilenguaje: limitado al inglés según los tags del modelo; el base soporta oficialmente 8 idiomas pero el autor no lo reclama para el adaptador.
- Ventana de contexto larga (131.072 tokens) heredada del base.
- Tool calling y function calling: presentes en el base Llama 3.1, aunque no verificados ni documentados para este adaptador.
- Encaje experimental en discusiones sobre matemática cuántica y probabilidad, según las notas del autor, sin benchmarks que lo respalden.
- No se documentan capacidades de visión, audio ni modo "thinking".

## Casos de uso
- Experimentación con LoRA y PEFT sobre Llama 3.1 8B: uso docente o de investigación para estudiar cómo se publica y carga un adaptador con `PeftModel.from_pretrained`.
- Reproducción de pipelines llama.cpp con LoRA en formato GGUF: útil para equipos que quieran montar un flujo con base Q4_K_M + adaptador F16 y validar consistencia de conversión.
- Prototipado de asistentes conversacionales en inglés sobre contextos largos (hasta 131.072 tokens), aprovechando la ventana del base.
- Estudio de licencias y redistribución de modelos derivados: el repositorio documenta explícitamente hashes y ficheros de verificación, útil como plantilla de auditoría.
- Chatbots temáticos de ciencia en entornos internos, siempre y cuando se asuma que la mejora sobre el base no está demostrada.
- Base para experimentación académica en "matemática cuántica conversacional", con la cautela de que no existen evaluaciones independientes y el propio autor lo señala.
- Evaluación comparativa de consumo de VRAM en inferencia para adaptadores LoRA F16 frente al base en Q4_K_M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor señala explícitamente que la prueba de generación reportada (una única ejecución con `--temp 0 --seed 42` que continúa "Berlin is the capital of" con "Germany") "no establece una ventaja de precisión" frente al base. No hay MMLU, HumanEval, GSM8K ni otras métricas.

## Requisitos de hardware
- El adaptador LoRA F16 ocupa 0,08 GB; los pesos reales residen en el modelo base de 8B.
- VRAM aproximada para el base: ~16 GB en F16/BF16; ~5-6 GB en Q4_K_M; ~8-9 GB en Q8_0.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB) para F16; RTX 3090/4080/3080 (10-24 GB) suficiente en cuantización Q4_K_M.
- Cabe en GPUs de consumo (RTX 3060 12 GB, RTX 4070) en cuantizaciones Q4/Q5.
- Despliegue mediante llama.cpp (`llama-completion -m ... --lora ...`), Ollama (requiere empaquetar el adaptador con el base), Transformers + PEFT y, presumiblemente, vLLM/TGI sin validación específica documentada.
- No se publican mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shafire/QuantumAI (LoRA sobre Llama 3.1 8B) | 8B (base) + LoRA r16 | 131.072 | Sin benchmarks; verificación funcional de una sola ejecución | Llama 3.1 Community | Hugging Face, GGUF en el repo |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 | Benchmarks públicos de Meta (MMLU, HumanEval, etc.) | Llama 3.1 Community | Hugging Face oficial |
| Adaptadores LoRA comunitarios sobre Llama 3.1 8B (p.ej. bartowski/Meta-Llama-3.1-8B-Instruct-GGUF como base de cuantización) | 8B | 131.072 | Depende del adaptador | Llama 3.1 Community | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | Benchmarks públicos | Apache 2.0 | Hugging Face |

QuantumAI comparte arquitectura, tamaño y contexto con el base oficial; la diferencia es el adaptador entrenado por el autor, sin evidencia pública de mejora. Frente a Mistral-7B-Instruct-v0.3 ofrece mayor contexto (131k frente a 32k) pero licencia más restrictiva que Apache 2.0.

## Limitaciones y advertencias
- No es un modelo autónomo: requiere cargar el base meta-llama/Llama-3.1-8B-Instruct o su GGUF correspondiente.
- Los cuatro shards safetensors incluidos son copias sin cambios del base; solo `adapter_model.safetensors` contiene la fine-tuning. Cualquier uso que ignore el adaptador estará sirviendo el base puro.
- No hay benchmarks independientes ni pruebas de calidad ética o matemática; el autor lo reconoce.
- Riesgo de alucinación en torno a conceptos de "matemática cuántica" sin base científica verificada en la documentación.
- Idiomas: solo inglés documentado en el adaptador, pese a que Llama 3.1 soporta oficialmente ocho.
- Licencia "other" que hereda la Llama 3.1 Community License y su política de uso aceptable: hay restricciones para uso comercial en determinados casos, obligación de atribución "Built with Llama" y de conservar el aviso de licencia.
- Repositorio pequeño (66 descargas, 1 like, actualizado en diciembre de 2026 pero creado en septiembre de 2024): no hay evidencia de mantenimiento activo ni de soporte.
- El tamaño total del repo (16,3 GB) refleja los shards del base, no el adaptador: la descarga es cara si solo se quiere el LoRA.
- Cualquier uso en producción debería ir precedido de evaluación propia sobre el dominio objetivo, dado que no existen métricas publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shafire/QuantumAI
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base en GGUF (bartowski, Q4_K_M): https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Adaptador LoRA F16 GGUF: https://huggingface.co/shafire/QuantumAI/resolve/e72bf02ddaa1592f8f0cbe575198d15ed8942827/Llama-QuantumAI-LoRA-F16.gguf
- Pesos PEFT originales: https://huggingface.co/shafire/QuantumAI/blob/b7da83707afa32023d4412dacf2faa3fb53f02a3/adapter_model.safetensors
- Licencia Llama 3.1 (referenciada en la card): LLAMA-3.1-LICENSE.txt en el repositorio
- Registro de prueba GGUF: gguf-test.json en el repositorio
- Verificación de shards: shard-check.json en el repositorio
- Listado en Academic Torrents: https://academictorrents.com/details/7b65a86418992d36ab2aedd5d1e99df01520c7ae
- Repositorio relacionado: https://huggingface.co/shafire/talktoaiZERO
- Card anterior con imágenes y descripción de entrenamiento: https://huggingface.co/shafire/QuantumAI/blob/b7da83707afa32023d4412dacf2faa3fb53f02a3/README.md
