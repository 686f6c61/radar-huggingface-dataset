# stdlogits/sprout-1.1

## Resumen
Sprout 1.1 es una familia de modelos base densos de lenguaje desarrollada por Standard Logits, disenados como "organismos de interpretabilidad" para investigacion en interpretabilidad mecanistica. Actualiza la version 1.0 (853M) incorporando atencion multi-cabeza completa (en lugar de GQA 2:1), una compuerta de salida sigmoide de rango completo en Gated DeltaNet y, en la variante bTGA/bGDN, matrices de enrutamiento bilineal por cabeza.

La familia se distribuye en tres escalas: `micro` (~900M), `nano` (538M) y `pico` (266M), todas con 16 capas y una mezcla hibrida de 12 capas de Gated DeltaNet y 4 capas de atencion global NoPE. El contexto de entrenamiento es de 4.096 tokens y el dataset utilizado es `HuggingFaceFW/dclm_100BT-shuffled`. La variante insignia `micro` alcanza 897.920.528 parametros (TGA) o 903.163.408 (bTGA/bGDN).

Su relevancia radica en que ambas variantes `micro` comparten geometria de tronco, inicializacion emparejada byte a byte y orden de datos, diferenciandose solo en las matrices `B_h`. Esto permite comparaciones controladas a nivel de mecanismo, algo poco comun en modelos abiertos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 12 capas Gated DeltaNet + 4 capas MHA global NoPE (transformer híbrido con SSM/recurrencia lineal) |
| Parametros totales | 897.920.528 (TGA micro) / 903.163.408 (bTGA/bGDN micro) / 538.063.920 (nano) / 265.837.136 (pico) |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints en safetensors presuntamente; no detallado en la model card) |

## Arquitectura y entrenamiento
Cada modelo tiene 16 capas repartidas en cuatro celdas de 4 capas. Las capas globales de atencion multi-cabeza (MHA) se ubican en las posiciones L3, L7, L11 y L15, con atencion NoPE (sin codificacion posicional), RMSNorm en Q/K y compuerta de salida. Las 12 capas restantes usan Gated DeltaNet (GDN) con convolucion de kernel 4 y compuerta sigmoide de rango completo sin sesgo. La FFN es SwiGLU densa y los embeddings están desatados (untied) con vocabulario GPT-NeoX de 50.304 tokens.

La innovacion principal de la variante bTGA/bGDN es el enrutamiento bilineal QK: matrices `B_h` (256x256 en MHA, 128x128 en GDN) inicializadas a la identidad sobre una esfera Hyperball de radio `sqrt(d)`, añadidas tras SiLU y normalizacion sobre las queries, sin modificar claves, valores ni estado de decodificacion. Todas las variantes se entrenaron sobre `HuggingFaceFW/dclm_100BT-shuffled` con el mismo orden de datos. No se reporta uso de RLHF ni DPO: son modelos base preentrenados.

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y respuesta a tareas de sentido comun y comprension lectora (evaluado en HellaSwag, PIQA, ARC, Winogrande, BoolQ, OBQA, SciQ, LAMBADA).
- Idoneo para investigacion en interpretabilidad mecanistica por diseno (organismos controlados con inicializacion emparejada).
- Analisis de contribucion por cabeza y comparativas de mecanismos entre TGA y bTGA/bGDN.
- Contexto de 4.096 tokens para tareas de documento corto o conversacion breve.
- No se documenta soporte de tool calling, agentes, vision, audio, modo thinking ni capacidades multilingues.

## Casos de uso
- Investigacion en interpretabilidad mecanistica: comparar TGA frente a bTGA/bGDN con la misma inicializacion y datos permite aislar el efecto de las matrices `B_h` en circuitos de atencion.
- Estudio de hibridos SSM-atencion: proporciona puntos de control a tres escalas (`micro`, `nano`, `pico`) para analizar como escala el rendimiento de Gated DeltaNet frente a MHA global.
- Reproduccion de experimentos: la misma ordenacion de datos y la inicializacion byte a byte hacen de estos modelos una referencia reproducible para validar tecnicas de interpretabilidad.
- Benchmark de aprendizaje de caracteristicas: con vocabulario GPT-NeoX y datos DCLM estandar, sirven como base para sondear representaciones lineales.
- Prototipado docente: modelos de 266M-900M permiten demostraciones en aula con hardware modesto.
- Baseline para destilacion o ajuste fino en dominio ingles: como modelos base MIT, pueden adaptarse a tareas de generacion de texto en ingles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados zero-shot (`acc_norm` donde aplica, `acc` en otro caso):

| Modelo | Tokens (step) | Val loss | HellaSwag | PIQA | ARC-E | ARC-C | Winogrande | BoolQ | OBQA | SciQ | LAMBADA (acc/ppl) | Media 9 tareas |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprout 1.1 TGA (micro) | 18,7B (17.799) | 2,675 | 51,4 | 70,8 | 55,8 | 29,4 | 57,3 | 57,3 | 32,4 | 79,8 | 54,4 / 8,29 | 54,3% |
| Sprout 1.1 bTGA/bGDN (micro) | 18,7B (17.799) | 2,671 | 51,2 | 72,1 | 56,0 | 29,4 | 57,0 | 55,4 | 35,0 | 79,8 | 54,9 / 8,18 | 54,5% |
| Sprout 1.1 bTGA/bGDN (nano) | 10,5B (13.352) | 2,798 | 44,2 | 68,6 | 52,1 | 26,7 | 54,4 | 60,2 | 31,8 | 77,7 | 48,0 / 11,45 | 51,5% |
| Sprout 1.1 bTGA/bGDN (pico) | 4,67B (8.905) | 2,995 | 35,9 | 65,0 | 45,0 | 24,1 | 51,1 | 53,2 | 29,6 | 72,1 | 41,3 / 18,95 | 46,4% |

Referencia interna: Sprout 1.0 TGA (micro, 17,5B tokens) obtuvo val loss 2,680 y 54,3% de media en las 9 tareas. En la comparativa emparejada micro, bTGA/bGDN mejora ligeramente a TGA (54,5% frente a 54,3%; PIQA 72,1 vs 70,8; OBQA 35,0 vs 32,4). No se incluyen comparativas con modelos externos.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: ~1,8 GB para `micro` (~900M), ~1,1 GB para `nano` (538M) y ~0,5 GB para `pico` (266M).
- En cuantizacion int8 o int4 la huella se reduce aproximadamente a la mitad y a la cuarta parte, aunque no se documentan formatos de cuantizacion soportados.
- GPU recomendadas: `micro` puede ejecutarse en RTX 3060/4060 8GB o superiores, y en A100/H100 para servido de mayor throughput. `nano` y `pico` caben en GPUs consumer de 4-8 GB.
- Cabe en GPU consumer: si, en todas las escalas; `micro` en tarjetas con 4GB o mas en BF16, `pico` incluso en portatiles con 2-4 GB.
- Opciones de despliegue: al ser modelos PyTorch con arquitectura hibrida GDN+MHA, no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada. La ejecucion de referencia es mediante PyTorch y checkpoints del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sprout 1.1 micro | 897,9M / 903,2M | 4.096 | MIT | Hibrido GDN+MHA; foco en interpretabilidad |
| Sprout 1.0 | 853M | No disponible | MIT | Version previa con GQA 2:1, sin compuerta de rango completo |
| Sprout 1.1 nano | 538M | 4.096 | MIT | Misma arquitectura a menor escala |
| Sprout 1.1 pico | 265,8M | 4.096 | MIT | Misma arquitectura a escala minima |

No se dispone en la informacion proporcionada de datos comparativos con modelos externos de tamano similar (Pythia, OLMo, SmolLM, etc.), por lo que la comparativa externa queda como no disponible.

## Limitaciones y advertencias
- Modelos base preentrenados: no estan alineados con instrucciones, no tienen RLHF/DPO y requieren ajuste fino para tareas conversacionales o de seguimiento de instrucciones.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay cobertura multilingue documentada.
- Rendimiento modesto en razonamiento y sentido comun (media 9 tareas de 54,5% en `micro`, 46,4% en `pico`); no aptos para tareas de razonamiento complejo en produccion.
- Riesgo de alucinacion inherente a modelos base sin alineacion.
- Sesgos: no se documenta analisis de sesgos; al entrenarse sobre DCLM, hereda los sesgos y distribucion de ese corpus.
- Licencia MIT: permite uso comercial sin restricciones, pero no se ofrece soporte ni garantias.
- Soporte de herramientas de inferencia (vLLM, llama.cpp, Ollama) no confirmado; requiere codigo de referencia.
- Creado en diciembre de 2026 con 0 descargas y 4 likes; comunidad muy reducida, sin validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/stdlogits/sprout-1.1
- Version anterior Sprout 1.0: https://huggingface.co/stdlogits/sprout
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/dclm_100BT-shuffled
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
