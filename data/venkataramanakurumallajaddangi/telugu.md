# VenkataRamanaKurumallajaddangi/Telugu

## Resumen

Jaddangi AI Telugu es un modelo de lenguaje de tipo decoder-only transformer desarrollado por Kurumalla Venkataramana (Jaddangi AI) y entrenado desde cero especificamente para el idioma telugu. El autor declara variantes de 78 millones, 0,5 mil millones, 1 mil millones y 3 mil millones de parametros, todas compartiendo la misma arquitectura base con Grouped Query Attention (GQA), activaciones SwiGLU, RMSNorm y embeddings posicionales rotatorios (RoPE). La ficha de la model card detalla la configuracion de la variante pequena: `d_model = 576`, 12 capas, 8 cabezas de consulta y 2 cabezas clave-valor.

El modelo aborda la escasez de LLMs nativos para telugu, un idioma con mas de 80 millones de hablantes pero con representacion limitada en corpus de preentrenamiento multilingues. Se ha entrenado en dos fases: preentrenamiento sobre texto puro en telugu (Wikipedia y C4) y ajuste supervisado (SFT) sobre pares de instrucciones en telugu derivados del dataset `10xtechnologieS`, con un formato de chat basado en los roles `మనుషుడు:` (usuario) y `సహాయకుడు:` (asistente).

Es relevante por su caracter de modelo construido integramente desde cero (tokenizer SentencePiece propio de 32k, arquitectura custom en PyTorch) y por su licencia Apache 2.0, que permite uso comercial. No obstante, el repositorio presenta senales de escasa validacion: cero descargas, cero likes y ausencia total de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only custom (GQA, SwiGLU, RMSNorm, RoPE) |
| Parametros totales | 78M / 0,5B / 1B / 3B (variantes declaradas; la model card detalla la de 78M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch; no se publican GGUF ni safetensors funcionales) |
| Idiomas soportados | telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`Telugu_Model_Instruct_V2.pt`) con `model_state_dict`; tokenizer SentencePiece (`telugu_spm.model`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de implementacion propia. Para la variante de 78M los hiperparametros declarados son: dimension del modelo 576, 12 capas, atencion GQA con 8 cabezas de consulta y 2 de clave-valor (ratio 4:1, lo que reduce el coste de KV cache), activacion SwiGLU en las capas feed-forward, normalizacion RMSNorm y RoPE para codificar posiciones. El tokenizer es un SentencePiece entrenado especificamente para telugu con un vocabulario de 32 000 tokens. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del corpus ni la longitud de contexto nativa.

El pipeline de entrenamiento consta de dos etapas: preentrenamiento sobre un corpus de texto telugu (Wikipedia y C4) con precision mixta FP16/BF16 y acumulacion de gradientes para reducir el uso de memoria; y ajuste supervisado (SFT) sobre pares de instruccion-respuesta en telugu derivados del dataset `10xtechnologieS`, orientado a adoptar una persona de asistente conversacional. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La carga del modelo requiere definir previamente la clase `TeluguGPT` y la `Config` en el espacio de trabajo del usuario, ya que el repositorio no incluye codigo de arquitectura importable.

## Capacidades

- Generacion de texto en telugu con un formato de chat fijo basado en turnos `మనుషుడు:` / `సహాయకుడు:`.
- Respuesta a instrucciones en telugu tras el ajuste SFT (estilo chatbot de ayuda).
- Continuacion de texto y generacion libre a partir de un prompt.
- Tokenizer nativo para telugu con 32k tokens, lo que reduce la fragmentacion respecto a tokenizers multilingues genericos.
- Capacidades multilingues: limitadas al telugu segun la metadata (`language: te`).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo de agente: no disponible.
- Vision, audio o modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Generacion de texto en telugu para prototipos: util para experimentar con generacion nativa en telugu en entornos de investigacion con recursos limitados, gracias a la variante de 78M que puede ejecutarse en CPU.
- Ajuste fino especifico de dominio: al ser un modelo pequeno con licencia Apache 2.0, sirve como base para fine-tuning sobre corpus especializados en telugu (legal, agricola, sanitario) sin restricciones comerciales.
- Chatbot de bajo coste en telugu: la variante de 78M o 0,5B puede desplegarse en hardware modesto para asistentes conversacionales simples, aceptando la calidad limitada propia del tamano.
- Investigacion sobre tokenizers de bajos recursos: el SentencePiece de 32k especifico para telugu es un artefacto reutilizable para estudiar eficiencia de tokenizacion en lenguas dravidicas.
- Educacion e investigacion academica: modelo de referencia para comparar arquitecturas custom frente a modelos multilingues preentrenados en tareas de telugu.
- Generacion de contenido editorial asistida: borradores de articulos o resumenes en telugu que un humano revisa y corrige, adecuado por el coste computacional bajo de las variantes pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,16 GB para la variante de 78M, 1 GB para 0,5B, 2 GB para 1B y 6 GB para 3B (solo pesos, sin overhead de activaciones ni KV cache).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para todas las variantes; la de 78M funciona incluso en CPU.
- Cabe en GPU consumer: si, todas las variantes declaradas caben en GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: limitadas. Al usar una arquitectura custom en PyTorch con `.pt`, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa. El unico camino documentado es cargar la clase `TeluguGPT` en Python con PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jaddangi AI Telugu | 78M / 0,5B / 1B / 3B | no disponible | telugu | Apache 2.0 | Pesos `.pt` custom, sin benchmarks |
| Sarvam-1 (Sarvam AI) | 2B | 8k (aprox.) | indios, incl. telugu | no disponible | Pesos publicados, con benchmarks |
| Gemma 2 2B | 2B | 8k | multilingue | Gemma license | Pesos safetensors, ecosistema amplio |
| Qwen2.5 1.5B | 1,5B | 32k | multilingue | Apache 2.0 | Pesos safetensors, GGUF, vLLM |

La comparativa es orientativa: los modelos alternativos cuentan con evaluaciones publicas y soporte de herramientas de inferencia estandar, mientras que Jaddangi AI Telugu carece de ambos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en ninguna tarea.
- Riesgo elevado de alucinacion y respuestas incoherentes, especialmente en las variantes pequenas (78M, 0,5B).
- La model card mezcla cuatro tamanos en un unico repositorio sin especificar que pesos corresponden a cada uno ni como seleccionarlos.
- El repositorio ocupa 427 GB, lo que sugiere pesos en precision completa y multiples variantes; el peso real de la variante de 78M no se detalla.
- Requiere cargar codigo de arquitectura custom (`TeluguGPT`, `Config`) no incluido en el repositorio, lo que dificulta la reproducibilidad.
- Contexto maximo no documentado: no se puede planificar su uso en tareas de contexto largo.
- Solo telugu: inutilizable para castellano u otros idiomas.
- Sin soporte de tool calling ni agentes, lo que limita su integracion en pipelines automatizados modernos.
- Cero descargas y cero likes en Hugging Face: ausencia de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion hace arriesgado su despliegue en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VenkataRamanaKurumallajaddangi/Telugu
- Dataset de instrucciones citado (`10xtechnologieS`): no disponible enlace directo en la informacion proporcionada.
- Paper o blog tecnico: no disponible.
- Repositorio de codigo: no disponible.
