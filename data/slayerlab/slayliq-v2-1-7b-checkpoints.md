# SlayerLab/SlayLiq-v2-1.7B-checkpoints

## Resumen

SlayLiq-v2 1.7B es una ejecución de preentrenamiento en curso desarrollada por SlayerLab, cuyo objetivo es validar una arquitectura y un tokenizador mas baratos computacionalmente que mantengan la calidad de SlayLiq sobre el mismo corpus de texto. El modelo tiene 1.741 millones de parametros (cuerpo de 1.472,6M) y emplea una arquitectura hibrida que intercala convoluciones cortas con puerta, atencion de ventana deslizante y atencion global, en lugar de un transformer denso convencional. El repositorio publicado contiene exclusivamente checkpoints intermedios de preentrenamiento, no una version afinada ni evaluada.

El interes de esta publicacion es fundamentalmente de investigacion: permite a la comunidad inspeccionar la evolucion del entrenamiento cada 5% del texto planificado y comparar el progreso frente a SlayLiq en puntos equivalentes en bytes de texto. El modelo se entrena sobre datos en ingles y polaco, con un vocabulario de 131.072 tokens (tokenizador v10, 128K merges) y un contexto de entrenamiento de 4.096 tokens por secuencia. La ejecucion esta activa y se anaden nuevos checkpoints a medida que avanza.

No se trata de un modelo listo para produccion: los pesos son checkpoints en bruto de PyTorch en fp32 (unos 7 GB cada uno), requieren el codigo del modelo Slayer, que aun no es publico, y no han pasado por instruccion ni por evaluacion final. Cualquier uso practico queda condicionado a la disponibilidad futura de dicho codigo y de una version afinada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida intercalada conv–SWA–conv–global ×6 (12 convoluciones cortas con puerta, 6 bloques de atencion de ventana deslizante, 6 bloques de atencion global) |
| Parametros totales | 1.741,0M (cuerpo 1.472,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento); recall evaluado en 1.024–4.096 tokens |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints fp32) |
| Idiomas soportados | Ingles (en) y polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch weights-only en fp32 (state_dict + config), ~7 GB por fichero; requiere el codigo del modelo Slayer, no publico |
| Dimension del modelo (d_model) | 2.048 |
| Capa feed-forward | SwiGLU 8.192 |
| Atencion | GQA con 16 cabezas de consulta y 2 cabezas KV (dim. de cabeza 128) |
| Ventana de atencion deslizante | 256 tokens |
| Kernel de convolucion | 7 |
| Tokenizador | v10, 131.072 tokens de vocabulario, 128K merges |
| RoPE | θ 1e4 en SWA; θ 1e6 en la mitad de cada cabeza global |

## Arquitectura y entrenamiento

La arquitectura abandona el transformer denso por un esquema intercalado de 24 bloques en patron conv–SWA–conv–global repetido seis veces. Cada ciclo contiene dos convoluciones cortas con puerta (kernel 7), un bloque de atencion de ventana deslizante de 256 tokens y un bloque de atencion global. Esta combinacion busca reducir el coste de atencion en secuencias largas manteniendo capacidad de mezcla local mediante convoluciones. Incorpora normalizacion QK, puerta sigmoide en la salida de atencion, RMSNorm tipo sandwich y embeddings atados. El uso de dos valores distintos de RoPE (1e4 en SWA y 1e6 en la mitad de cada cabeza global) sugiere una estrategia para extender la resolucion posicional en el contexto global.

El entrenamiento usa el mismo texto y orden de empaquetado que SlayLiq (packs c01 a c06), con documentos barajados dentro de cada pack mediante semilla fija, en ingles y polaco. El lote es de 64 × 4.096 tokens por paso (262.144 tokens). El optimizador combina Muon 0.02 sobre matrices 2D con AdamW 6e-4 sobre embeddings, normas y kernels de convolucion, con weight decay 0.1 y clipping 1.0. El schedule contempla 1.000 pasos de warmup, LR constante hasta el 80% de los 82.772 pasos previstos y decaimiento 1−√ hasta 6e-5. Se entrena en bf16 sobre 8× B200 (instancias spot).

Los checkpoints publicados corresponden a los pasos 4.100 (1,07B tokens, 5%), 8.277 (2,17B, 10%), 12.416 (3,25B, 15%), 16.554 (4,34B, 20%) y 20.693 (5,42B, 25%). La evaluacion compara bits por byte en texto retenido EN y PL y recall de contexto largo, aunque los puntos del 5–15% son solo indicativos porque SlayLiq aun leia sus fuentes inglesas en secuencia en esa fase.

## Capacidades

- Generacion de texto autoregresiva en ingles y polaco, limitada al estado de preentrenamiento en bruto.
- Modelado de lenguaje base: no hay afinado por instrucciones, por lo que no cabe esperar seguimiento fiable de instrucciones ni formato conversacional.
- Mezcla local y global: las convoluciones con kernel 7 y la ventana deslizante de 256 tokens capturan dependencias locales, mientras los bloques globales cubren el contexto completo de 4.096 tokens.
- Recall de contexto largo: la model card reporta evaluacion de recall entre 1.024 y 4.096 tokens, lo que indica interes en tareas de recuperacion dentro del contexto.
- Capacidad multilingue limitada a en y pl; no se declaran otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: comparar la curva de perdida de esta ejecucion conv–SWA–global frente a un transformer denso equivalente en parametros y tokens, usando los checkpoints del 5% al 25% como puntos de control.
- Estudio de eficiencia de tokenizadores: analizar el efecto del tokenizador v10 de 131.072 tokens y 128K merges sobre bits por byte en ingles y polaco frente a SlayLiq.
- Evaluacion de estrategias posicionales: examinar el impacto de RoPE con θ 1e4 en SWA y θ 1e6 en cabezas globales sobre tareas de recall en ventanas de 1.024 a 4.096 tokens.
- Analisis de estabilidad de entrenamiento: inspeccionar los checkpoints intermedios para detectar divergencias, saturacion de normas o comportamiento anómalo de las puertas de atencion con el optimizador Muon.
- Fine-tuning exploratorio en polaco: partir de un checkpoint del 25% (5,42B tokens vistos) para tareas downstream en polaco, asumiendo que la calidad base aun es inferior a la de un modelo completamente entrenado.
- Reproducibilidad y auditoria: verificar la integridad de los pesos mediante los sumas SHA-256 incluidas en `SHA256SUMS` y replicar la comparacion de bits por byte contra SlayLiq.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| BPB en texto EN retenido | En paridad con SlayLiq (+0,2% a favor de SlayLiq al 15%) | Indicativo; la comparacion directa empieza al 20% |
| BPB en texto PL retenido | +1,9% respecto a SlayLiq | Indicativo; no son resultados finales |
| Recall de contexto largo | Evaluado en 1.024–4.096 tokens | Sin cifras publicadas en la informacion disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; los checkpoints publicados son fp32 (~7 GB de pesos), lo que exigiria al menos unos 7 GB solo para pesos, mas activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo en 8× B200 en bf16; para inferencia no se especifican GPU objetivo.
- Cabe en GPU consumer: probablemente en tarjetas con 16 GB o mas en fp32, o menos si se convierte a bf16/fp16, pero no hay datos oficiales ni formato cuantizado publicado.
- Opciones de despliegue: no disponible; el codigo del modelo Slayer no es publico, por lo que vLLM, llama.cpp, Ollama o TGI no pueden cargar estos checkpoints sin una implementacion previa de la arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlayLiq-v2 1.7B (checkpoints) | 1.741,0M | 4.096 tokens | Hibrida conv–SWA–global | no disponible | Solo checkpoints de preentrenamiento; requiere codigo no publico |
| SlayLiq (referencia del autor) | no disponible | no disponible | no disponible | no disponible | Referencia interna de comparacion; sin datos publicos en la informacion disponible |
| Alternativas de ~1,7B (p. ej. modelos densos de tamano similar) | ~1,5–2B | 4K–32K tipicamente | Transformer denso | variable | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Estado de preentrenamiento: los checkpoints no estan afinados ni evaluados; no deben usarse como asistentes ni en produccion.
- Dependencia de codigo no publico: cargar los pesos requiere el codigo del modelo Slayer, aun no liberado, lo que bloquea su uso practico fuera de SlayerLab.
- Licencia no especificada: no hay terminos de uso comercial declarados; debe tratarse como no apto para uso comercial hasta que se aclare.
- Idiomas limitados: solo ingles y polaco; no hay garantias en castellano ni en otros idiomas.
- Contexto corto: 4.096 tokens de entrenamiento, insuficiente para casos que requieran ventanas mayores.
- Riesgo de alucinacion y salidas incoherentes: al ser un modelo base parcialmente entrenado (25% del texto planificado en el checkpoint mas avanzado), la calidad del texto generado sera limitada.
- Sesgos desconocidos: no se documenta composicion del dataset ni filtrado, por lo que no puede evaluarse el sesgo.
- Resultados indicativos: las cifras de BPB publicadas no son finales y la comparacion directa con SlayLiq solo es valida a partir del 20% del entrenamiento.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K que permitan situar el modelo frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/SlayLiq-v2-1.7B-checkpoints
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
