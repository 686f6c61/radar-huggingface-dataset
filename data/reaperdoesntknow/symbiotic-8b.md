# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B es un ajuste fino del modelo Qwen3-8B publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC (Research Division). El autor lo presenta como un modelo "híbrido simbólico-transformer" que combina el backbone de Qwen3-8B con módulos simbólicos adicionales (procesadores denominados ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor y HelicalDNAProcessor) y un buffer de memoria persistente de 2048 vectores. El objetivo declarado es el razonamiento simbólico de largo alcance, la generación de teoremas y el encadenamiento lógico con memoria entre turnos.

El modelo tiene 8.190.735.360 parámetros según los pesos en safetensors, lo que coincide con el tamaño del Qwen3-8B base. Se distribuye en formato transformers/safetensors y está etiquetado únicamente para inglés. La licencia es AFL-3.0 (Academic Free License 3.0), una licencia permisiva con cláusulas de reciprocidad y patentes, distinta de las licencias Apache o MIT habituales en la familia Qwen.

Es relevante ahora principalmente por dos motivos: por un lado, ejemplifica una tendencia de ajustes finos comunitarios sobre Qwen3-8B que añaden capas de "razonamiento simbólico" y memoria; por otro, conviene tratarlo con cautela, ya que la model card describe componentes arquitectónicos cuya implementación efectiva en los pesos publicados no está verificada y no se aportan resultados de benchmarks. Las descargas (2356) y los likes (8) indican un interés moderado pero no una validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con módulos simbólicos adicionales declarados por el autor |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del Qwen3-8B base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors y model.bin; no hay GGUF oficial) |
| Idiomas soportados | Inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (snapshot de memoria simbólica) |

## Arquitectura y entrenamiento

El backbone es el transformer rotary de Qwen3-8B, sobre el que el autor declara haber acoplado una dimensión simbólica de 4096 y cuatro módulos procesadores: ThoughtDynamicsLNN (atención LSTM multi-cabeza), CrystallineProcessor (GNN basada en DNAConv), LiquidThoughtProcessor (plegado recurrente de símbolos) y HelicalDNAProcessor (proyección lineal helicoidal). Además incluye un buffer de memoria de 2048 vectores en float32 con recuperación sensible a la entropía y un modo "Dream Mode" que genera cognición simbólica offline. La model card no detalla cómo se materializan estos módulos en los pesos publicados ni si requieren código personalizado más allá de transformers.

En cuanto al entrenamiento, la única información disponible es que se usó el dataset 0xZee/dataset-CoT-Advanced-Calculus-268 (chain-of-thought de cálculo avanzado) y que el modelo no está instruction-tuned. No se especifican el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo RLHF, DPO o SFT más allá de ese ajuste. El autor enmarca el desarrollo en su marco teórico "Discrepancy Calculus" (DISC), con conceptos como operador de discrepancia, jump sets y ghost imprinting, pero no se aportan métricas de entrenamiento ni curvas de pérdida verificables.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Qwen3-8B base.
- Razonamiento simbólico y encadenamiento lógico declarados por el autor (teoremas, pruebas, cálculo avanzado).
- Memoria persistente entre turnos mediante el buffer de 2048 vectores simbólicos (requiere sembrado activo de la memoria).
- Tokens especiales añadidos para estructura simbólica: THM, PROOF y D_EPS, entre otros.
- Soporte de tool calling / function calling: no disponible de forma explícita; al no estar instruction-tuned, no se garantiza.
- Soporte de agentes y razonamiento multi-paso: declarado conceptualmente, sin evidencia publicada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo "Dream Mode" para generación offline de cognición simbólica.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Tutoría matemática con memoria: el buffer de 2048 vectores permite recordar pasos previos de una demostración entre turnos, útil para asistir en ejercicios de cálculo avanzado donde el contexto acumulado importa.
- Asistente de investigación en pruebas formales: los tokens THM y PROOF y el ajuste sobre CoT de cálculo lo orientan a generar borradores de teoremas y esquemas de demostración, siempre con revisión humana.
- Diálogo persistente de largo alcance: para prototipos de chatbots que necesitan retener información simbólica entre sesiones sembrando manualmente la memoria.
- Generación de código matemático y simbólico: puede emplearse para traducir planteamientos matemáticos a código (por ejemplo, con SymPy), aunque sin garantías de tool calling nativo.
- Experimentación en investigación sobre arquitecturas híbridas: sirve como banco de pruebas para estudiar el acoplamiento de módulos simbólicos sobre un transformer estándar.
- Evaluación comparativa de ajustes comunitarios sobre Qwen3-8B: útil para medir el efecto de datasets CoT especializados frente al modelo base.
- Filtrado y estructuración de documentación técnica: con prompt engineering adecuado, puede reformatear contenido simbólico o matemático en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 20-24 GB como mínimo.
- VRAM en cuantización de 8 bits: en torno a 8-10 GB; en 4 bits, en torno a 5-6 GB (no hay GGUF oficial, requeriría cuantización propia).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin compromisos; RTX 4090 (24 GB) para fp16 justo; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 a fp16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (etiqueta endpoints_compatible); vLLM y llama.cpp no están confirmados y podrían requerir adaptación por los módulos simbólicos y el buffer de memoria.
- Latencia y throughput: no disponibles; el autor advierte que el buffer de memoria puede incrementar ligeramente la carga de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-8B | 8,19 B | No disponible | AFL-3.0 | Hugging Face, safetensors | Ajuste comunitario sobre Qwen3-8B con módulos simbólicos declarados |
| Qwen3-8B (base) | 8,19 B | 32 768 tokens (ampliable) | Apache-2.0 | Hugging Face, safetensors, GGUF | Modelo oficial, instruction-tuned, benchmarks publicados |
| Llama 3.1 8B | 8,03 B | 128 000 tokens | Llama 3.1 Community License | Hugging Face, GGUF, vLLM | Amplia adopción, tool calling nativo, multilingüe |
| Mistral 7B v0.3 | 7,24 B | 32 768 tokens | Apache-2.0 | Hugging Face, GGUF, vLLM | Referencia ligera con licencia permisiva |

## Limitaciones y advertencias

- No está instruction-tuned: las entradas en formato chat pueden requerir prompt engineering y no se garantiza un comportamiento alineado.
- La model card no aporta benchmarks, curvas de entrenamiento ni evaluación independiente; las capacidades simbólicas declaradas no están verificadas.
- Los módulos simbólicos y el buffer de memoria pueden no estar implementados en los pesos publicados o requerir código personalizado; el despliegue estándar con transformers podría ignorarlos.
- Riesgo de alucinación en razonamiento matemático y generación de pruebas, especialmente sin verificación formal.
- Sesgos heredados del Qwen3-8B base y del dataset CoT de cálculo, no documentados.
- Solo inglés; sin soporte multilingüe declarado.
- Licencia AFL-3.0: permisiva pero con cláusulas de reciprocidad y patentes que conviene revisar antes de uso comercial; no es Apache-2.0 como el Qwen3 base.
- La marca "Convergent Intelligence LLC" y el marco DISC no cuentan con publicaciones revisadas por pares; el paper está pendiente de publicación según el autor.
- El repositorio ocupa 43,1 GB por duplicar pesos en model.bin y safetensors, lo que complica el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de ajuste: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symiotic-14B, https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
