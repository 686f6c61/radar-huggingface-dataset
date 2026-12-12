# Qigaitoutou/shabi-onnx

## Resumen

`shabi-onnx` es un modelo de lenguaje de 1.700 millones de parámetros derivado de `Qwen/Qwen3-1.7B-Base` mediante ajuste fino supervisado (SFT) y una ablación direccional de capas, y posteriormente cuantizado a 4 bits para su ejecución con ONNX Runtime GenAI. Lo desarrolla el usuario Qigaitoutou y su propósito es deliberadamente atípico: no generar respuestas correctas, sino producir "lapsus" o errores de habla plausibles en chino, simulando el momento en que un personaje se equivoca al hablar por estar ebrio, distraído o somnoliento.

El modelo está pensado como una capa de "tronco encefálico" dentro de Born, un plugin de mundo sobre DSH que mantiene personajes con memoria y línea temporal. En lugar de que un modelo grande escriba cada intervención, `shabi-onnx` aporta el instante de imperfección humana con un coste mínimo: 988 MB en disco, menos de 1 GB de RAM y ejecución en CPU sin GPU dedicada.

Su relevancia es acotada pero interesante como experimento: demuestra un caso de uso donde la alineación hacia la corrección se revierte de forma controlada mediante proyección ortogonal sobre los pesos de atención y MLP, y donde la cuantización INT4 permite mantener el modelo residente y disponible para intercalar frases en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas, hidden 2048, 16 cabezas de atención, 8 cabezas KV |
| Parámetros totales | 1.700 millones (aproximado, base Qwen3-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | INT4 (Q4, u8 con escala f16) sobre todas las MatMul; LayerNorm, embedding y caché en f16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai), con `shabi.onnx`, `shabi.onnx.data` y `genai_config.json` |
| Vocabulario | 151.936 tokens (`Qwen2Tokenizer`) |
| Tamaño del repositorio | 1,0 GB (988 MB empaquetado) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de Qwen3 con 28 capas, dimensión oculta 2048, 16 cabezas de atención y 8 cabezas KV (GQA), con un vocabulario de 151.936 tokens y contexto de 32.768. Sobre esta base se aplicaron tres etapas. Primero, un ajuste fino supervisado con 942 muestras de "lapsus reales" en chino, sin etiquetas de preferencia ni RLHF, donde cada ejemplo tiene dos líneas: una frase de contexto telegráfica de 5 a 12 caracteres y una línea de diálogo transcrita literalmente de errores humanos reales procedentes de foros de 2005-2015, grupos de Douban y citas directas de noticias. El autor declara que no se usó contenido generado por LLM y que 28 reglas de calidad se validaron por script.

La segunda etapa es una ablación direccional: en las capas 14 a 27 se calcula un vector residual `r` que separa respuestas racionales de respuestas incoherentes, obtenido a partir de 10 pares de muestras contrastadas y de la media de los últimos 3 tokens en la fase de generación. Ese vector se elimina de `self_attn.o_proj` y `mlp.down_proj` mediante proyección ortogonal `W ← W − α · r (rᵀ W)` con α = 1.0 (ajustable entre 0.8 y 1.2). Las primeras 14 capas no se tocan para preservar reconocimiento de caracteres, gramática y comprensión factual básica. La tercera etapa es la exportación a ONNX Runtime GenAI y la cuantización INT4 con `MatMulNBitsQuantizer`, reduciendo de aproximadamente 3,4 GB en fp16 a 988 MB, con reutilización de KV mediante `past_present_share_buffer`.

## Capacidades

- Generación de texto breve en chino con formato de dos líneas: contexto telegráfico seguido de `> ` y una frase de respuesta.
- Producción deliberada de errores de habla plausibles (lapsus, confusiones, frases truncadas) en lugar de respuestas correctas.
- Simulación de estados alterados: embriaguez, sobresalto, somnolencia o vergüenza social.
- Integración como capa de personaje dentro de un sistema mayor (Born), intercalando intervenciones cortas.
- Ejecución en CPU mediante ONNX Runtime GenAI, sin necesidad de GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta visión, audio ni modo "thinking".
- Capacidad multilingüe limitada al chino; no se declaran otros idiomas.
- No apto para preguntas generales: el conocimiento factual se debilita intencionadamente.

## Casos de uso

- Personajes de rol conversacional: dentro de Born, el modelo se invoca cuando un personaje debe "fallar" al hablar (por ejemplo, al tropezar o al despertarse), aportando una frase incoherente pero verosímil que el modelo principal no produciría por su sesgo hacia la corrección.
- Narrativa interactiva y videojuegos: se puede insertar como capa de diálogo para enemigos o NPC en estados alterados, generando líneas breves con latencia baja en CPU y sin coste de GPU.
- Simulación de testigos o entrevistas: en prototipos de investigación sobre comunicación imperfecta, permite generar respuestas con errores controlados para estudiar cómo reaccionan otros sistemas o usuarios.
- Pruebas de robustez de pipelines: sirve como generador de entradas "sucias" o malformadas en chino para evaluar la tolerancia de correctores ortográficos, sistemas de ASR o clasificadores de intención.
- Creación de contenido de ficción: escritores pueden usarlo para obtener variantes de una misma escena donde el personaje dice algo incorrecto, ajustando α para modular el grado de incoherencia.
- Demostración educativa de ablación de direcciones: útil en docencia o divulgación para ilustrar cómo una proyección ortogonal sobre pesos puede revertir un comportamiento aprendido (la corrección) sin reentrenar.
- Prototipos de "compañero de mesa" o ambientación: en instalaciones interactivas, el modelo puede intercalar comentarios erráticos en segundo plano con un consumo de memoria inferior a 1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de lapsus, y el autor no reporta comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 1 GB en INT4 (988 MB de pesos más overhead de runtime y caché KV).
- GPU recomendadas: no requiere GPU; el autor indica que funciona en CPU. Cualquier GPU moderna puede acelerar la inferencia, pero no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: sí, por tamaño; el formato ONNX Runtime GenAI permite ejecución en CPU y en GPU sin especificar requisitos mínimos.
- Opciones de despliegue: ONNX Runtime GenAI (`onnxruntime-genai`) con `genai_config.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato ONNX no es directamente compatible con ellos.
- Latencia y throughput: el autor afirma "latencia conversacional en CPU" y "arranque en frío de pocos segundos", sin cifras concretas de tokens por segundo.
- Almacenamiento: 1,0 GB de repositorio; `shabi.onnx.data` (976 MB) debe estar en el mismo directorio que `shabi.onnx`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| shabi-onnx | 1,7 B | 32.768 | ONNX INT4 | Apache 2.0 | Lapsus en chino, rol |
| Qwen3-1.7B-Base | 1,7 B | 32.768 | safetensors | Apache 2.0 | Modelo base generalista |
| Qwen3-1.7B | 1,7 B | 32.768 | safetensors, GGUF | Apache 2.0 | Modelo instruct alineado |

La comparación directa con el modelo base es la más relevante: `shabi-onnx` es una derivación del mismo con comportamiento invertido en corrección y formato restringido a ONNX. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: el corpus cubre ebriedad, vergüenza social, sobresalto y somnolencia; fuera de esos escenarios las salidas dejan de parecer humanas.
- Puede producir incoherencia excesiva: con α alto genera frases sin estructura; el autor lo describe como decisión de diseño, no como error, y recomienda reajustar α.
- Solo chino; no hay soporte declarado para otros idiomas.
- No es un modelo de propósito general: su conocimiento factual está debilitado a propósito y no debe usarse como chatbot.
- Corpus de solo 942 muestras, insuficiente para cubrir la variedad de lapsus del chino.
- Riesgo de alucinación alto por diseño; las salidas no deben tratarse como información fiable.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo (errores deliberados) hace inadecuado su uso en atención al cliente o tareas donde la corrección sea requisito.
- Dependencia de ONNX Runtime GenAI: no hay pesos en safetensors ni GGUF, lo que limita el ecosistema de herramientas compatible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- La fecha de creación indicada (2026-12-11) es posterior a la fecha habitual de publicación; conviene verificar la procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qigaitoutou/shabi-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- Documentación de Qwen3: https://qwen.readthedocs.io/
