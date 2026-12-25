# Pan-Junyu/LaBraM-at-Scale

## Resumen
LaBraM at Scale es una familia de 10 encoders tipo Transformer para senales EEG entrenados con el objetivo de masked neural-token modeling, presentada por Jun-Yu Pan, Ruicheng Yin, Bao-Liang Lu, Dongsheng Li, Wei-Long Zheng y Yansen Wang. El trabajo (arXiv:2611.03165) fija la arquitectura y el objetivo de LaBraM y escala de forma sistematica tanto el corpus de pretraining (de 25.067 a 79.910 horas de EEG, mas de 500 datasets) como el tamano del modelo (de 5,8M a 1.970M parametros). El resultado es una familia de encoders preentrenados en tres conjuntos (Quark, Atom y Molecule) que sirven como backbone para tareas de interfaz cerebro-computadora y neurociencia.

La relevancia del modelo reside en que proporciona representaciones EEG generales que superan a los modelos preentrenados previos en 23 tareas downstream, tanto en fine-tuning completo como en linear probing, y que pueden acoplarse a un LLM (Qwen3 de 0,6B a 32B) para clasificacion EEG-Qwen3 unificada. El estudio tambien caracteriza leyes de escalado macro (loss de pretraining sigue una ley de potencia tipo Chinchilla con \(R^2 = 0.994\)) y muestra que, dentro de una misma ejecucion, seguir reduciendo la loss de masked tokens puede degradar la transferencia downstream. Los pesos se publican en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (LaBraM) con tokenizer de parches EEG y objetivo de masked neural-token modeling |
| Parametros totales | 5,8M a 1,97B segun variante (10 encoders en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada en forma `[channels, time]` a 200 Hz; sin declarar ventana maxima) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp32/bf16; no se detalla en la informacion) |
| Idiomas soportados | Ingles (senal EEG, sin idioma natural asociado) |
| Licencia | MIT |
| Formato de pesos | safetensors (peso default ~13,3 GB; repo total 15,5 GB) |

Variantes de encoder identificadas: `labram_base_patch200_200`, `labram_large_patch200_200`, `labram_huge_patch200_200` y `labram_giant_patch200_200`, con sets de pretraining `quark/` (familia 25k), `atom/` (familia 49k) y `molecule/` (familia 79k). Existe tambien un conjunto `best-full-ft` con los 10 modelos con mayor media Full-FT en las 23 tareas.

## Arquitectura y entrenamiento
LaBraM at Scale mantiene fijo el encoder Transformer de LaBraM y su objetivo de masked neural-token modeling, y varia sistematicamente el corpus y el tamano del modelo. Se entrenan 10 encoders entre 5,8M y 1,97B parametros sobre tres corpus EEG progresivamente mas amplios (25.067, 49.000 y 79.910 horas, respectivamente family 25k/49k/79k) que en conjunto cubren mas de 500 datasets. Las senales se normalizan de forma distinta por familia: Quark y Atom escalan la senal por 1/100, mientras que Molecule aplica z-score por canal con recorte a +/-15. Los pesos en safetensors incluyen el encoder y las cabezas de pretraining.

El estudio reporta varias innovaciones y hallazgos tecnicos: (1) una ley de escalado macro en la loss de pretraining de Atom (forma Chinchilla, \(R^2 = 0.994\)) que predice ganancias de Full-FT entre modelos (\(R^2 = 0.914\), \(\rho = -0.975\)); (2) un fenomeno de desacoplamiento dentro de una misma ejecucion por el cual seguir reduciendo masked-token loss puede degradar la transferencia downstream y especializar la capa final; (3) evidencia de que ampliar la cobertura de datasets pesa mas que ampliar solo la duracion (\(H_* \propto P^{0.292}\)); (4) para probing congelado, preservar la estructura de parches (`MODE=lp_nopool`) gana +4,87 pp de media frente a average pooling global, y las features a mitad de profundidad exponen ganancias Base-to-Large 7,5x mayores que la capa final; y (5) un pipeline de decodificacion EEG-Qwen3 compartida que escala Qwen3 de 0,6B a 32B.

## Capacidades
- Representaciones generales para senales EEG multicanal: encoders preentrenados utilizables como backbone en clasificacion EEG y tareas downstream (23 tareas evaluadas en el trabajo).
- Fine-tuning completo (Full-FT) y linear probing (LP) con dos modos de pooling (`lp_pool` y `lp_nopool`, este ultimo retiene la estructura de parches).
- Transferencia amplia a siete dominios EEG distintos, con retencion del 91%-100% (Full-FT) y 92%-100% (LP) del mejor rendimiento por dominio.
- Aprendizaje multitarea y evaluacion en 23 tareas de clasificacion EEG.
- Integracion con LLMs via decodificacion EEG-Qwen3 compartida (Qwen3-0,6B a 32B) para clasificacion unificada.
- No es un modelo de lenguaje: no genera texto, codigo ni hace tool calling; sus capacidades son de representacion/clasificacion sobre senales EEG.
- Capacidad de adaptacion con manifiestos de pesos y scripts de descarga (`scripts/download_checkpoint.py`) y de evaluacion (`scripts/run_eval.sh`).

## Casos de uso
- Diagnostico asistido de trastornos neurologicos a partir de registros EEG: usar el encoder (p. ej. `molecule-base` o `molecule-huge`) con fine-tuning sobre datasets clinicos (epilepsia, trastornos del sueno) para clasificacion multi-clase, aprovechando el pretraining sobre 79.910 horas.
- Interfaces cerebro-computadora (BCI) para control de dispositivos: adaptar el encoder con linear probing (`MODE=lp_nopool`) sobre senales de imagineria motora para obtener buenos resultados con pocas etiquetas y bajo coste de reentrenamiento.
- Neurociencia cognitiva y estudios de potenciales evocados: extraer embeddings a mitad de profundidad (donde el trabajo reporta mayores ganancias de capacidad Base-to-Large) para analisis exploratorio, decodificacion de estados cognitivos y estudios de carga mental.
- Decodificacion EEG-lenguaje: acoplar el encoder a Qwen3 (por ejemplo `molecule-huge + Qwen3-8B`, con 50,50 +/- 2,17% medio en las 23 tareas) para sistemas de comunicacion asistida o generacion de descripciones a partir de actividad cerebral.
- Benchmarking y evaluacion de modelos EEG: usar los 10 modelos y el conjunto `best-full-ft` como linea base reproducible para comparar nuevos metodos de pretraining o tokenizacion EEG.
- Monitorizacion y deteccion de anomalias en entornos de investigacion (laboratorios, estudios con voluntarios): clasificacion de segmentos EEG por ventana a 200 Hz con modelos ligeros (family 5,8M-200M) para procesamiento en tiempo casi real.
- Sistema de recomendacion de arquitectura: emplear las leyes de escalado reportadas (\(H_* \propto P^{0.292}\), prediccion de Full-FT) para decidir tamano de encoder y corpus antes de entrenar un modelo EEG propio.

## Benchmarks y rendimiento
Los resultados publicados se reportan como media sobre 23 tareas EEG y sobre subconjuntos estrictos sin solapamiento de pretraining (FT-9 y LP-9).

| Metrica | Mejor resultado reportado | Referencia / margen |
|---|---|---|
| Full-FT 23 tareas | Molecule-H: 58,02% | +2,58 pp sobre REVE Large (Atom-L*: 59,05%, +3,61 pp) |
| Linear Probing 23 tareas | Quark-G: 54,33% | +1,24 pp sobre CodeBrain |
| Full-FT strict FT-9 (sin solapamiento) | Molecule-H: 61,03% | +3,15 pp |
| LP strict LP-9 (sin solapamiento) | Quark-G: 59,05% | +3,56 pp |
| Encoders Large/Huge/Giant vs. baseline externo | >= +0,77 pp FT-9; >= +1,77 pp LP-9 | Todos superan a todos los baseline externos |
| Retencion por dominio (Full-FT) | 91%-100% | Sobre mejor por dominio en 7 dominios EEG |
| Retencion por dominio (LP) | 92%-100% | Sobre mejor por dominio en 7 dominios EEG |
| `lp_nopool` vs. average pooling | +4,87 pp de media | Sobre 26 modelos probados |
| Ganancias de capacidad (mitad de profundidad) | 7,5x mayores que en capa final | Base-to-Large |
| EEG-Qwen3 (Molecule-H + Qwen3-8B) | 50,50 +/- 2,17% | Media sobre 23 tareas |
| Ley de escalado (loss Atom) | \(R^2 = 0.994\) (Chinchilla-form); \(R^2 = 0.914\), \(\rho = -0.975\) para Full-FT | Sobre modelos Atom |

Nota: las metricas de pretraining/downstream corresponden a evaluacion sobre el conjunto de 23 tareas, no a benchmarks de lenguaje tipo MMLU/HumanEval/GSM8K; no se reportan esos benchmarks.

## Requisitos de hardware
- VRAM estimada: depende de la variante. Encoders de 5,8M-200M caben holgadamente en GPU consumer; Huge (cientos de millones) y Giant (~1,97B parametros) requieren mayor presupuesto (p. ej. ~4-8 GB en fp16 para Giant solo en pesos, mas activaciones y overhead de TensorFlow/PyTorch). El repo completo pesa 15,5 GB (13,3 GB de pesos en el conjunto default).
- GPU recomendadas: A100/H100 para Giant y para Full-FT de Molecule-H; RTX 4090/A6000 para Huge; RTX 3090/4090 o incluso GPUs integradas para Base/Large.
- Cabe en GPU consumer: Base y Large si; Huge y Giant probablemente con bf16 y batch pequeno (no se aportan cifras oficiales de memoria).
- Opciones de despliegue: inferencia en PyTorch via los scripts del repositorio (`scripts/run_eval.sh`, `MODE=ft`, `MODE=lp_pool`, `MODE=lp_nopool`); carga directa de safetensors con `safetensors.torch.load_file`; integracion EEG-Qwen3 con Qwen3-0,6B a 32B. No se documentan soportes tipo llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Pretraining EEG | Resultado 23 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaBraM at Scale (Molecule-H) | hasta 1,97B | 79.910 h, +500 datasets | 58,02% Full-FT; 54,33% LP (Quark-G) | MIT | Hugging Face + GitHub |
| REVE Large | no disponible | no disponible | 55,44% Full-FT (referencia) | no disponible | no disponible |
| CodeBrain | no disponible | no disponible | 53,09% LP (referencia) | no disponible | no disponible |
| Atom-L* (misma familia, no referencia externa) | no disponible | 49.000 h aprox. | 59,05% Full-FT | MIT | Hugging Face |

Nota: REVE Large y CodeBrain citados como baseline externo por el paper. El paper compara contra 16 baseline pretrained y 3 modelos supervisados, pero los nombres y resultados completos no se detallan en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos; los datos provienen de mas de 500 datasets EEG con probable sesgo hacia poblaciones y paradigmas experimentales de investigacion.
- Riesgo de alucinacion: el modelo no es generativo en lenguaje natural, por lo que la "alucinacion" se manifiesta como falsos positivos/negativos en clasificacion EEG; su acoplamiento a Qwen3 hereda riesgos generativos del LLM.
- Limitaciones de contexto o idioma: solo idioma ingles en la ficha del modelo (aunque el dato es EEG, no natural); no se especifica ventana maxima de tiempo ni numero maximo de canales.
- Solapamiento de pretraining: el paper muestra ledger de solapamiento; excluye fuentes solapadas en FT-9/LP-9. En uso real con datasets publicos puede haber fuga de datos si se evalua sobre los mismos datasets de pretraining.
- Restricciones de licencia: MIT permite uso comercial, pero los datasets EEG subyacentes pueden tener licencias propias no documentadas; revisar antes de uso comercial.
- Caveat de produccion: el trabajo reporta que seguir entrenando hasta reducir masked-token loss puede degradar la transferencia downstream; conviene monitorizar metricas downstream y usar `best-full-ft` en lugar de los checkpoints finales por defecto.
- No se documenta cuantizacion ni despliegue en stacks industriales (TGI, vLLM, Ollama), lo que limita su uso fuera de entornos PyTorch.
- El modelo asume senales `[channels, time]` a 200 Hz con `ch_names` y un split especifico; la integracion con hardware clinico requiere conversion/adaptacion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/Pan-Junyu/LaBraM-at-Scale
- Paper arXiv: https://arxiv.org/abs/2611.03165
- PDF: https://arxiv.org/pdf/2611.03165
- GitHub: https://github.com/AlbertMentat/LaBraM-at-Scale
- Project page: https://albertmentat.github.io/LaBraM-at-Scale/
- Guia de uso: https://github.com/AlbertMentat/LaBraM-at-Scale/blob/main/docs/USAGE.md
- Configuracion: https://huggingface.co/Pan-Junyu/LaBraM-at-Scale/blob/main/config.json
