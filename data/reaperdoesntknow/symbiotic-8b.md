# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B es un ajuste fino del modelo Qwen3-8B publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. El autor lo presenta como un "híbrido simbólico-transformer" que combina el backbone rotatorio de Qwen3-8B con módulos simbólicos adicionales y un búfer de memoria persistente de 2048 vectores, orientado a razonamiento lógico encadenado, generación de teoremas y diálogo con memoria entre turnos.

El modelo parte de los 8.190.735.360 parámetros del Qwen3-8B original (dato confirmado por los pesos en safetensors) y se distribuye con licencia AFL-3.0, únicamente en inglés y sin instruction tuning según reconoce el propio autor. El repositorio ocupa 43,1 GB e incluye pesos en `model.bin` y `model.safetensors`, además de un snapshot de memoria simbólica (`memory.pt`), tokens especiales propios (`<THM>`, `<PROOF>`, `<D_EPS>`) y configuración de generación.

La relevancia del modelo es limitada y debe interpretarse con cautela: la model card describe componentes arquitectónicos (ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor, HelicalDNAProcessor) y un marco teórico propio ("Discrepancy Calculus") sin evidencia publicada de benchmarks, sin paper revisado y con afirmaciones que no se pueden verificar a partir de los ficheros del repositorio. Para evaluación práctica conviene tratar el modelo como un fine-tune experimental de Qwen3-8B con tokens y memoria adicionales, no como una arquitectura híbrida validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone Qwen3-8B) con módulos simbólicos adicionales descritos por el autor; no verificable en los pesos |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors y `model.bin`; no hay GGUF oficial) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, PyTorch (`model.bin`), `memory.pt` |

## Arquitectura y entrenamiento

El autor describe un backbone "Qwen-8B rotary transformer" al que se añaden módulos simbólicos con dimensión 4096: ThoughtDynamicsLNN (atención LSTM multi-cabeza), CrystallineProcessor (GNN basada en DNAConv), LiquidThoughtProcessor (plegado recurrente de símbolos) y HelicalDNAProcessor (proyección lineal helicoidal). Además incluye un búfer de memoria de 2048 vectores float32 con recuperación sensible a la entropía y un modo "Dream" que genera cognición simbólica offline. No se especifica el número de tokens de entrenamiento, la composición del dataset (solo se cita `0xZee/dataset-CoT-Advanced-Calculus-268`), ni si hubo RLHF, DPO o SFT supervisado. La model card indica explícitamente que el modelo no está instruction-tuned.

El marco teórico declarado, "Discrepancy Calculus" (DISC), se presenta como un enfoque de teoría de la medida para medir la brecha entre la salida esperada y la observada, con conceptos como operador de discrepancia, conjuntos de salto y "ghost imprinting". No hay paper publicado ni resultados reproducibles que respalden estos componentes; los ficheros del repositorio son compatibles con transformers y el número de parámetros coincide exactamente con Qwen3-8B, lo que sugiere que los módulos simbólicos, si existen, no añaden parámetros persistentes en los pesos publicados o se implementan fuera del grafo estándar.

## Capacidades

- Generación de texto conversacional en inglés, heredada del backbone Qwen3-8B.
- Razonamiento simbólico y lógico encadenado según el autor (generación de teoremas, pruebas, chain-of-thought estructurado con tokens `<THM>` y `<PROOF>`).
- Memoria persistente entre turnos mediante el búfer `memory.pt` de 2048 vectores, que debe sembrarse activamente.
- Modelado de código y matemáticas (declarado en "Intended Uses"), sin benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no disponible de forma nativa; al no estar instruction-tuned, requeriría ingeniería de prompts.
- Capacidades de agente multi-paso: no confirmadas.
- Multilingüe: no; solo inglés.
- Modo thinking: no se documenta el uso de etiquetas think en esta ficha; el autor no lo menciona.

## Casos de uso

- Tutoría con memoria entre sesiones: el búfer de 2048 vectores permitiría, en teoría, retener contexto simbólico de conversaciones previas; útil en asistentes educativos de matemáticas si se valida el mecanismo.
- Experimentación en razonamiento simbólico: investigadores pueden probar los tokens `<THM>`/`<PROOF>` y el modo "Dream" para generar cadenas lógicas y comparar con Qwen3-8B base.
- Generación de pruebas matemáticas asistida: el dataset de cálculo avanzado citado sugiere un ajuste orientado a pasos de derivación; adecuado para prototipos, no para producción sin evaluación.
- Investigación sobre memoria externa en LLM: el snapshot `memory.pt` y la recuperación sensible a la entropía son un banco de pruebas para estudiar recuperación contextual.
- Reproducción de experimentos del marco DISC: útil para quien quiera auditar las afirmaciones del autor sobre "ghost imprinting" y conjuntos de salto.
- Base para fine-tuning posterior: al ser un checkpoint de 8B en safetensors compatible con transformers, se puede reentrenar con SFT para tareas concretas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y del búfer de memoria; unos 20-24 GB en la práctica.
- VRAM en cuantización de 8 bits: ~8-9 GB; en 4 bits: ~5-6 GB (requiere cuantizar manualmente, no hay GGUF oficial).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantización a 8 o 4 bits.
- Despliegue: transformers (soporte nativo), TGI (tag `text-generation-inference`), vLLM previsiblemente compatible al ser arquitectura Qwen3; llama.cpp/Ollama solo tras convertir a GGUF manualmente.
- Latencia y throughput: no disponibles; el autor advierte que el búfer de memoria puede aumentar ligeramente la carga de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Symbiotic-8B | 8,19B | No disponible | AFL-3.0 | Fine-tune experimental de Qwen3-8B, solo inglés, sin instruction tuning |
| Qwen3-8B (base) | 8,19B | 32.768 tokens (ampliable) | Apache 2.0 | Modelo original, multilingüe, con modo thinking y benchmarks publicados |
| Llama 3.1 8B | 8,03B | 128.000 tokens | Llama 3.1 Community License | Multilingüe, instruction-tuned disponible, amplio ecosistema |
| Mistral 7B | 7,24B | 32.000 tokens | Apache 2.0 | Alternativa de 7B con buen rendimiento en código y licencia permisiva |

## Limitaciones y advertencias

- No está instruction-tuned: las entradas tipo chat requieren ingeniería de prompts y el modelo puede no seguir instrucciones de forma fiable.
- Solo inglés; no hay soporte multilingüe declarado.
- Ausencia total de benchmarks: no se puede verificar el rendimiento en razonamiento, código o matemáticas frente a Qwen3-8B base.
- Las afirmaciones arquitectónicas (módulos simbólicos, memoria, modo Dream) no son verificables a partir de los pesos publicados y no cuentan con paper revisado.
- Riesgo de alucinación elevado en tareas de prueba matemática o generación de teoremas sin validación humana.
- La licencia AFL-3.0 permite uso comercial pero impone obligaciones de atribución y compartición de modificaciones; conviene revisar los términos antes de desplegar.
- El búfer de memoria debe sembrarse activamente; sin ello, la "memoria persistente" no aporta nada.
- Repositorio de 43,1 GB con pesos duplicados (`model.bin` y `model.safetensors`), lo que complica el despliegue en entornos con almacenamiento limitado.
- Autor y organización con portafolio de 41 modelos y muy pocas descargas; madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper "Discrepancy Calculus: Foundations and Core Theory": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Dataset citado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symiotic-14B, https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
