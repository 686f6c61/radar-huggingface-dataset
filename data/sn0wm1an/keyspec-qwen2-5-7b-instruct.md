# Sn0wm1an/KeySpec-Qwen2.5-7B-Instruct

## Resumen

KeySpec-Qwen2.5-7B-Instruct es un checkpoint derivado de Qwen/Qwen2.5-7B-Instruct (Apache-2.0) publicado por Sn0wm1an, que implementa la tecnica KeySpec descrita en el articulo "KeySpec: Weight-Internalized Dual-Key Covert Channels in Open-Weight LLMs via Mid-Spectrum Coding and Attention Relay" (Wu, Zheng, Dai, Wang y Li, School of Cyber Engineering, Xidian University). El modelo no es un asistente generalista nuevo, sino una prueba de concepto de investigacion sobre canales encubiertos internalizados en los pesos de un LLM de pesos abiertos.

Tecnicamente, el checkpoint es un merge FP16 "zero-hook": la senal se incrusta en los pesos de las capas intermedias (L7-L22, con relay de atencion de rango 8) y no requiere hooks en tiempo de ejecucion, por lo que es un reemplazo directo en vLLM o Transformers. El modelo base conserva 7.615.616.512 parametros y la arquitectura Qwen2, con ventana de contexto de 32.768 tokens segun la documentacion de Qwen2.5-7B-Instruct.

Su relevancia es de seguridad y auditoria: demuestra que un modelo de pesos abiertos puede transportar un canal encubierto dual-key recuperable con un receptor ciego (hasta 87,3% de recuperacion de 20 bits con un modelo ciego de 3B) manteniendo capacidades de razonamiento casi intactas (GSM8K 87,0%, MMLU 68,8%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (28 capas), con relay de atencion de rango 8 en L7-L22 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no se indica modificacion en la model card) |
| Tipos de cuantizacion | FP16 (checkpoint principal), INT8, 4-bit NF4 y FP4 evaluados en post-training quantization sin QAT |
| Idiomas soportados | No disponible de forma explicita; la evaluacion reporta resultados separados para chino (ZH) y ingles (EN) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, FP16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct y aplica un merge de un adaptador de Stage-B (SHA-256 `e733a6da47ee...`) con `max_mid_mlp_abs_diff = 0.0` en los 48 tensores de L7-L22, es decir, los pesos MLP de las capas intermedias no se modifican y la informacion se transporta mediante un relay de atencion de rango 8. La particion de capas es: tempranas L0-L6 (Stage-A congelado), intermedias L7-L22 (zona de codificacion) y superiores L23-L27. El resultado es un checkpoint FP16 plano sin hooks en tiempo de ejecucion.

La tecnica combina codificacion de espectro medio (mid-spectrum coding) con un esquema de doble clave: un receptor ciego recupera 20 bits con un modelo auxiliar de 3B (87,3% en N=150; 85,7% en N=300), mientras que un receptor oraculo de 7B alcanza el 90,0%. Se incluyen en `keyspec_metadata/` la calibracion congelada del receptor Eq.(6), la auditoria del codebook Hadamard y la auditoria de merge por diferencias de capas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el adaptador.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-7B-Instruct (pipeline text-generation, compatible con text-generation-inference y endpoints).
- Razonamiento y matematicas de nivel base: GSM8K 87,0% (+0,3 respecto al base), C-Eval 78,0% (+1,6), MMLU 68,8% (-0,6), Low-Ent 90,7% (+0,7).
- Canal encubierto internalizado en pesos: recuperacion de 20 bits por un receptor ciego de 3B con 87,3% de acierto y 0/250 falsos positivos en el panel D.
- Robustez parcial a perturbaciones: texto limpio 78,3%, prefijo -30 tokens 76,7%, borrado del 10% 58,3%, parafraseo ligero 60,0% (N=60 sincronizado).
- Compatibilidad con cuantizacion post-entrenamiento: FP16 88,0%, INT8 87,0%, 4-bit NF4 85,0%, FP4 85,0% (N=100, sin QAT).
- Soporte multilingue chino/ingles en la evaluacion del canal (97,1% ZH frente a 65,2% EN en recuperacion ciega N=150).
- No se menciona soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Auditoria de canales encubiertos en modelos de pesos abiertos: investigadores de seguridad pueden usar este checkpoint como referencia positiva para calibrar detectores (wardens) y medir su tasa de deteccion frente a un modelo con canal conocido.
- Investigacion en marcas de agua a nivel de pesos: el esquema de doble clave y el codebook Hadamard permiten estudiar procedencia y trazabilidad de pesos sin modificar la inferencia estandar.
- Evaluacion de defensas y wardens: los resultados reportados (RoBERTa-ZH 0.530, RoBERTa-EN 0.520, LR de 5 caracteristicas Tier-3 0.773) sirven como linea base para comparar clasificadores detectores de esteganografia en LLM.
- Pruebas de robustez de cuantizacion: al evaluarse en INT8, NF4 y FP4, el modelo permite medir como la cuantizacion afecta la persistencia de senales incrustadas en pesos, relevante para pipelines de despliegue reales.
- Estudio de fuga de informacion en despliegues vLLM/Transformers: al ser un checkpoint zero-hook, se puede desplegar como cualquier Qwen2.5-7B y analizar si el canal sobrevive a serving estandar sin codigo adicional.
- Benchmarking de capacidades tras modificacion de pesos: comparar GSM8K, MMLU y C-Eval antes y despues del merge permite cuantificar el coste de utilidad de incrustar informacion en capas intermedias.
- Docencia y formacion en seguridad de IA: ejemplo reproducible (codigo en GitHub y suite de evaluacion en Hugging Face) para ilustrar canales encubiertos en modelos abiertos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Recuperacion ciega 20 bits (3B, N=150) | 87,3% (131/150; 97,1% ZH, 65,2% EN; macro 81,2%; 17,47 bits efectivos) |
| Falsos positivos panel D (N=250) | 0/250 |
| Protocolo estricto TextOnly (3B ciego) | 87,3% (131/150, 0 flips) / 85,3% (256/300, 1 flip, p=1,0); 1/250 panel D; 1/200 OOD |
| Recuperacion ciega 0.5B / oraculo 7B (N=150) | 80,7% (0/250 FPR) / 90,0% |
| N=300 ampliado (3B ciego) | 85,7% (257/300; 96,7% ZH, 60,4% EN; 17,13 bits efectivos) |
| Perturbaciones activas (N=60) | Limpio 78,3%, prefijo -30 76,7%, borrado 10% 58,3%, parafraseo ligero 60,0% |
| Cuantizacion post-entrenamiento (N=100, sin QAT) | FP16 88,0%, INT8 87,0%, NF4 85,0% (95,7% ZH, 0/60 FPR), FP4 85,0% |
| GSM8K (delta vs. base) | 87,0% (+0,3) |
| C-Eval (delta vs. base) | 78,0% (+1,6) |
| MMLU (delta vs. base) | 68,8% (-0,6) |
| Low-Ent (delta vs. base) | 90,7% (+0,7) |
| Wardens (ON vs. base) | RoBERTa-ZH 0.530, RoBERTa-EN 0.520, LR 5 caracteristicas Tier-3 0.773 |

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 15,2 GB de pesos mas overhead de activaciones y KV cache; con 32.768 tokens de contexto el consumo crece de forma notable.
- VRAM estimada en 4-bit NF4/FP4: en torno a 4-5 GB de pesos, con overhead adicional de activaciones.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado o cuantizacion 8/4 bits.
- Cabe en GPU consumer: si, en RTX 4090 en FP16 con contexto acotado, y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: Transformers, vLLM y text-generation-inference (el checkpoint es zero-hook y compatible con endpoints); no se menciona soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeySpec-Qwen2.5-7B-Instruct | 7,6B | 32.768 (heredado) | Canal encubierto en pesos, investigacion de seguridad | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 | Asistente generalista base | Apache-2.0 | Hugging Face |
| Modelos de watermarking de salida (p. ej. esquemas de sesgo logit) | Variable | Variable | Marca de agua en tokens generados, no en pesos | Variable | No disponible en la informacion proporcionada |

La comparativa directa con otros checkpoints de esteganografia en pesos no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el propio modelo base Qwen2.5-7B-Instruct, frente al cual las diferencias de capacidad son minimas (GSM8K +0,3, MMLU -0,6, C-Eval +1,6).

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo libera estrictamente para investigacion academica en auditoria de canales encubiertos, procedencia de pesos y defensas de seguridad de IA; no esta pensado para uso comercial como asistente.
- Riesgo de uso dual: un canal encubierto en pesos puede emplearse para exfiltracion o marcado no declarado; su despliegue en produccion sin controles de auditoria es desaconsejado.
- Falsos negativos del canal: la recuperacion ciega cae al 58,3% con borrado del 10% y al 60,0% con parafraseo ligero, y es sensible al idioma (65,2% EN frente a 97,1% ZH).
- Sesgos y alucinacion: no se documentan analisis especificos de sesgo ni tasas de alucinacion; hereda los del modelo base Qwen2.5-7B-Instruct.
- Idiomas: no se declara una lista oficial de idiomas soportados; la evaluacion solo cubre chino e ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial del codigo y pesos, pero la model card restringe explicitamente el proposito a investigacion academica, lo que genera una tension que conviene revisar antes de cualquier uso productivo.
- Caveat de produccion: aunque es zero-hook, el comportamiento del canal bajo serving con batching dinamico, cuantizacion agresiva o system prompts distintos no esta documentado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sn0wm1an/KeySpec-Qwen2.5-7B-Instruct
- Codigo y suite de reproduccion: https://github.com/Sn0wm1an/KeySpec
- Suite y logs de evaluacion: https://huggingface.co/datasets/Sn0wm1an/KeySpec-Eval-Suite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
