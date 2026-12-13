# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B es un modelo de generacion de texto desarrollado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) a partir de un fine-tuning del modelo base Qwen3-8B de Alibaba. El modelo se presenta como un transformer hibrido con "cognicion simbolica" incorporada, combinando el backbone de Qwen3-8B con modulos simbolicos adicionales y un buffer de memoria persistente orientado a razonamiento logico y conversaciones con memoria entre turnos.

La propuesta del autor es ambiciosa: razonamiento simbolico de larga memoria, generacion de teoremas, encadenamiento logico y dialogo con contexto persistente. Sin embargo, la model card esta envuelta en un marco teorico propio ("Discrepancy Calculus") con referencias a papers aun no publicados, y no aporta resultados de benchmarks ni detalles verificables sobre el proceso de entrenamiento o la eficacia real de los modulos simbolicos anadidos.

Con 8.190.735.360 parametros (dato real de los safetensors), licencia AFL-3.0 y solo ingles declarado, el modelo tiene un interes limitado para produccion: no esta instruction-tuned segun el propio autor, no dispone de versiones GGUF publicadas y su repo ocupa 43,1 GB, lo que sugiere pesos en precision alta (probablemente BF16) mas artefactos adicionales como `memory.pt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-8B rotary) con modulos simbolicos adicionales (LSTM multi-head, GNN DNAConv, proyeccion helicoidal) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (no se publican versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (recomendado) y model.bin (PyTorch); incluye memory.pt |

## Arquitectura y entrenamiento

El modelo parte del backbone de Qwen3-8B, un transformer decoder-only con atencion rotatoria (RoPE). Sobre esa base, el autor declara haber anadido un conjunto de modulos simbolicos con dimension 4096: ThoughtDynamicsLNN (atencion LSTM multi-cabeza), CrystallineProcessor (GNN basada en DNAConv), LiquidThoughtProcessor (plegado recurrente de simbolos) y HelicalDNAProcessor (proyeccion lineal helicoidal). Ademas incorpora un buffer de memoria de 2048 vectores en float32 con recuperacion basada en entropia, y un modo "Dream Mode" que genera cognicion simbolica offline. La model card describe el conjunto como "Hybrid Symbolic-Transformer".

No se especifica el numero de tokens de entrenamiento, la composicion del dataset (solo se cita `0xZee/dataset-CoT-Advanced-Calculus-268`), ni si hubo RLHF, DPO o SFT. El autor indica explicitamente que el modelo no esta instruction-tuned. Tampoco se detalla como se integran los modulos simbolicos en el grafo de inferencia ni si requieren codigo personalizado mas alla de `transformers`. El marco "Discrepancy Calculus" que el autor cita como base metodologica remite a documentos alojados en Hugging Face con DOI, pero no a publicaciones revisadas por pares.

## Capacidades

- Generacion de texto en ingles con backbone Qwen3-8B.
- Razonamiento simbolico y encadenamiento logico segun el autor (sin evidencia publica de benchmarks).
- Generacion de teoremas y pruebas, con tokens especiales declarados como `<THM>`, `<PROOF>` y `<D_EPS>`.
- Memoria persistente entre turnos mediante buffer de 2048 vectores simbolicos (`memory.pt`).
- Conversacion general (aunque sin instruction tuning, requiere prompt engineering).
- Modelado de codigo y matematicas a nivel declarativo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso mas alla del "reasoning" simbolico declarado.
- Sin capacidades de vision ni audio.
- No se mencionan etiquetas think en la model card.

## Casos de uso

- Tutoria con memoria de sesion: el buffer de memoria permite mantener contexto simbolico entre turnos, util para asistentes educativos que necesitan recordar el hilo de una demostracion matematica a lo largo de una conversacion.
- Investigacion en razonamiento simbolico: sirve como banco de pruebas para estudiar la integracion de modulos simbolicos sobre un transformer estandar, dado que el autor publica los componentes y la memoria por separado.
- Generacion asistida de pruebas formales: los tokens `<THM>` y `<PROOF>` permiten estructurar salidas de teoremas y demostraciones, aprovechables en prototipos de asistentes de matematicas.
- Experimentacion academica con marcos teoricos alternativos: el modelo se puede usar para reproducir o contrastar las afirmaciones del marco Discrepancy Calculus en entornos controlados.
- Base para fine-tuning posterior: al ser un fine-tune de Qwen3-8B con licencia AFL-3.0, se puede partir de el para tareas en ingles que requieran razonamiento estructurado, aunque conviene validar primero que los modulos simbolicos no degradan el backbone.
- Prototipos de dialogo con contexto largo en ingles: para demos de investigacion donde la persistencia de memoria sea el criterio principal y no la calidad conversacional pulida.
- Evaluacion de robustez de modelos hibridos: util en estudios comparativos sobre si los modulos simbolicos anadidos aportan ventaja medible frente al Qwen3-8B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8,19 mil millones de parametros x 2 bytes), mas overhead de activaciones y del buffer de memoria simbolica.
- VRAM estimada en FP32: alrededor de 32,8 GB, inviable en GPUs de consumo.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para BF16; RTX 4090 (24 GB) puede alojar los pesos en BF16 pero con margen ajustado para contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion, que no esta publicada.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No hay versiones GGUF, por lo que llama.cpp y Ollama no son viables sin conversion manual; vLLM no esta confirmado para los modulos simbolicos personalizados.
- Latencia y throughput: no disponibles. El autor advierte que el buffer de memoria puede incrementar ligeramente la carga de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Symbiotic-8B | 8,19 B | No disponible | AFL-3.0 | safetensors, bin | Fine-tune de Qwen3-8B con modulos simbolicos, solo ingles, sin benchmarks |
| Qwen3-8B (base) | 8,19 B | 32 768 tokens (estandar en Qwen3) | Apache 2.0 | safetensors, GGUF | Modelo original, multilingue, con benchmarks publicos y ecosistema amplio |
| Llama 3.1 8B | 8,03 B | 131 072 tokens | Llama 3.1 Community License | safetensors, GGUF | Multilingue, instruction-tuned, amplio soporte de despliegue |
| Mistral 7B v0.3 | 7,24 B | 32 768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa ligera con ecosistema maduro |

La comparativa deja claro que Symbiotic-8B compite en la misma franja de parametros que Qwen3-8B, Llama 3.1 8B y Mistral 7B, pero carece de benchmarks, de versiones cuantizadas y de instruction tuning, ademas de limitarse al ingles. Frente a su propio modelo base, la unica diferencia documentada son los modulos simbolicos y el buffer de memoria, sin evidencia publica de mejora.

## Limitaciones y advertencias

- No esta instruction-tuned: las entradas tipo chat requieren prompt engineering y el modelo puede no seguir instrucciones de forma fiable.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No hay benchmarks publicados ni evaluacion independiente de los modulos simbolicos; las afirmaciones de la model card no son verificables.
- El marco teorico "Discrepancy Calculus" remite a documentos propios con DOI pero sin publicacion revisada por pares, lo que reduce la trazabilidad cientifica.
- Riesgo de alucinacion elevado en tareas de generacion de teoremas y pruebas, ya que no hay validacion formal integrada.
- La licencia AFL-3.0 permite uso comercial pero impone obligaciones de atribucion y comparticion de modificaciones; conviene revisar los terminos antes de desplegar en produccion.
- El buffer de memoria (`memory.pt`) debe sembrarse activamente y su inferencia es "offline-evolved", lo que anade complejidad operativa y posibles inconsistencias entre sesiones.
- Ausencia de versiones GGUF, AWQ o GPTQ limita el despliegue en hardware de consumo y en runtimes ligeros.
- El repo ocupa 43,1 GB, probablemente por duplicar pesos en `model.bin` y `model.safetensors`, lo que complica el almacenamiento y la descarga.
- No se documenta soporte de tool calling ni de agentes, lo que descarta su uso en pipelines de automatizacion complejos sin desarrollo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Dataset citado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symiotic-14B, https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
