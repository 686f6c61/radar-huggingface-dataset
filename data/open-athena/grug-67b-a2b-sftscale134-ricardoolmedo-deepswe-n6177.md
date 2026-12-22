# open-athena/Grug-67B-A2B-SFTScale134-RicardoOlmedo-DeepSWE-n6177

## Resumen

Grug-67B-A2B-SFTScale134-RicardoOlmedo-DeepSWE-n6177 es un ajuste fino (SFT) de un modelo de mezcla de expertos (MoE) de 67.078.882.816 parametros totales, desarrollado por open-athena sobre su modelo base Grug-67B-A2B-Datakit-SFT-262K-2026.10.05. Forma parte de un estudio de escalado de datos de SFT agentico dentro de la receta Exp1, y en concreto es el brazo de mayor dosis entrenado exclusivamente con la particion `deepswe` del dataset `ricdomolm/deepseek-synthetic` (6.177 trayectorias completas).

La arquitectura es un MoE Grug de 26 capas con 256 expertos y enrutamiento top-4, contexto de 262.144 tokens y vocabulario de 128.256 tokens. Se entrena con 31 actualizaciones sobre secuencias de 262.144 tokens, en precision bf16, con el optimizador Grug MoE MuonH. El interes actual del modelo radica en que sirve como artefacto de investigacion para medir transferencia cruzada entre familias de benchmarks (SWE, matematicas, salud, agentes de terminal) cuando el entrenamiento se restringe a una sola particion.

El propio autor lo declara un artefacto de investigacion no evaluado exhaustivamente y no necesariamente seguro. Ademas, los pesos se publican bajo OpenMDW 1.1, pero los datos de entrenamiento son CC BY-NC 4.0, por lo que la restriccion de uso no comercial se hereda al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Grug, 26 capas, 256 expertos, enrutamiento top-4 |
| Parametros totales | 67.078.882.816 (67B) |
| Parametros activos | A2B (aproximadamente 2B activos, segun la nomenclatura A2B del modelo) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 para pesos; restriccion no comercial heredada de datos CC BY-NC 4.0 |
| Formato de pesos | safetensors (39 shards BF16), tokenizer, config.json, generation_config.json |
| Vocabulario | 128.256 tokens |
| Modelo base | open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05 (revision ac60d9401820953943f5a56e06f36e13c86b12d6) |
| Tamano del repositorio | 134,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de tipo Grug con 26 capas, 256 expertos y enrutamiento top-4, con una ventana de contexto de 262.144 tokens y un vocabulario de 128.256 tokens. La nomenclatura A2B indica un regimen de aproximadamente 2B parametros activos sobre 67B totales.

El ajuste se realiza con la receta archivada Exp1, identica en todas las dosis de la fase 3 del estudio: 31 actualizaciones (presupuesto programado `ceil(6.177 / 200)`), lotes de 256 secuencias de 262.144 tokens, optimizador Grug MoE MuonH con learning rate 5e-5, momento 0,95 Nesterov, cinco pasos quinticos, betas 0,9062 / 0,95, sin weight decay, sin gradient clipping y esquema constante. La funcion de perdida se aplica solo a los turnos del asistente, con z-loss de 1e-4 y multiplicador de learning rate de 5,66 para tokens especiales. El empaquetado admite hasta 256 documentos por secuencia. El entrenamiento se ejecuto en 128 H100 (16 nodos x 8) en el cluster `cw-rno2a`, con parametros, computo y salida en bf16.

Los datos provienen exclusivamente de la particion `deepswe` del dataset `ricdomolm/deepseek-synthetic` (revision 68135eb233746d430197a9cc2da295a4e4409857), que contiene las 6.177 trayectorias completas usadas. La exportacion incluye 39 shards BF16 en safetensors, ficheros de tokenizer, `config.json` y `generation_config.json` con stop ids `[128001, 128009]` y los valores de muestreo de servicio de Marin: `do_sample: true`, `temperature: 0.6`, `top_p: 0.95`.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, con perdida restringida a turnos del asistente.
- Razonamiento de cadena larga (etiqueta `long-chain-of-thought`), orientado a tareas agenticas.
- Ingenieria de software y resolucion de tareas SWE, al estar ajustado sobre trayectorias `deepswe`.
- Soporte de contexto muy largo: 262.144 tokens, util para repositorios, trazas de agente y documentos extensos.
- Capacidad de agente multi-paso inferida por el tipo de datos de entrenamiento (trayectorias completas de SWE); no se detalla soporte explicito de tool calling o function calling en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento explicito (thinking mode): no disponible como capacidad documentada; las etiquetas think no se mencionan en la model card.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre escalado de datos de SFT agentico: el modelo es el brazo DeepSWE-only de mayor dosis del estudio #134, por lo que se usa para medir transferencia cruzada frente a otros brazos y frente al modelo base en familias de benchmarks no entrenadas.
- Evaluacion de transferencia en tareas SWE: al estar ajustado solo con trayectorias `deepswe`, permite analizar si el ajuste mejora SWE-bench Pro V2 y SWE-bench Science o si degrada otras capacidades (matematicas, salud, agentes de terminal).
- Analisis de olvido catastrofico: la comparacion con el modelo base 10/05 SFT en IMO-AnswerBench, IMO-ProofBench, HealthBench, PaperBench y Terminal-Bench 2.1 sirve para cuantificar el coste de especializar en una sola particion.
- Reproduccion de recetas de entrenamiento: la receta Exp1 esta documentada con hiperparametros concretos (MuonH, lr 5e-5, betas, z-loss, empaquetado), lo que permite reproducir o variar el ajuste en entornos de investigacion con 128 H100.
- Experimentos de contexto largo en investigacion: la ventana de 262.144 tokens y el empaquetado de hasta 256 documentos por secuencia permiten estudiar el comportamiento del modelo en tareas de recuperacion y razonamiento sobre contextos extensos.
- Servido experimental con transformers: el repositorio incluye `generation_config.json` con stop ids y valores de muestreo de Marin, por lo que puede desplegarse como endpoint compatible con la libreria transformers para pruebas internas no comerciales.
- Referencia para estudios de datos sinteticos: al derivar de `ricdomolm/deepseek-synthetic`, sirve como punto de comparacion para evaluar el impacto de datos sinteticos de tipo DeepSWE en modelos MoE de 67B.

## Benchmarks y rendimiento

Resultados de la fase 3 sellada del estudio #134, comparados con el modelo base (10/05 SFT). Entre parentesis, intentos puntuados / asignados. IMO-AnswerBench e IMO-ProofBench usan el flujo de presupuesto de finalizacion del autor a 131k de contexto con un juez Qwen 3.8 27B; los cuatro benchmarks agenticos usan el harness Pi a 132k de contexto.

| Benchmark | Este modelo | Base (10/05 SFT) |
|---|---:|---:|
| IMO-AnswerBench (399x4, held out) | 50,85% (1593/1596) | 64,29% (1596/1596) |
| IMO-ProofBench (60x8, held out) | 20,01% (479/480) | 33,10% (480/480) |
| HealthBench (1.000, held out) | 27,69% (980/1000) | 35,52% (1000/1000) |
| SWE-bench Pro V2 (642) | 5,14% (642/642) | 5,94% (640/642) |
| PaperBench Code-Dev (20x3, held out) | 0,18% (60/60) | 0,67% (60/60) |
| Terminal-Bench 2.1 (89x5, held out) | 1,84% (433/445) | 4,20% (431/445) |
| SWE-bench Science (118x4) | 0,00% (472/472) | 0,00% (470/472) |

En todos los benchmarks reportados, el ajuste DeepSWE-only empeora las puntuaciones respecto al modelo base, incluidas las dos tareas SWE objetivo (SWE-bench Pro V2 baja de 5,94% a 5,14%; SWE-bench Science se mantiene en 0,00%). Las puntuaciones, intervalos, reglas de cobertura, diferencias de protocolo respecto a la implementacion de referencia y todos los rollouts almacenados estan en marin-community/marin-logbooks#134.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 67.078.882.816 parametros en BF16, los pesos ocupan aproximadamente 134 GB, lo que exige al menos dos GPU de 80 GB o cuantizacion para caber en menos memoria.
- GPU recomendadas: el entrenamiento se ejecuto en 128 H100 (16 nodos x 8) en bf16; para inferencia en bf16 se requiere un multiplo de GPU con al menos 80 GB (H100, A100 80 GB) o mayor.
- Cabe en GPU de consumo: no disponible; con 134 GB en BF16 no cabe en una RTX 4090 (24 GB) sin cuantizacion, y no se publican pesos cuantizados.
- Opciones de despliegue: transformers (libreria declarada en el repositorio) y endpoints compatibles (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Precision de entrenamiento: bf16 en parametros, computo y salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SWE-bench Pro V2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grug-67B-A2B-SFTScale134-RicardoOlmedo-DeepSWE-n6177 | 67B totales (A2B activos), MoE 26 capas, 256 expertos top-4 | 262.144 tokens | 5,14% | OpenMDW 1.1 con restriccion no comercial heredada | Hugging Face (27 descargas) |
| Grug-67B-A2B-Datakit-SFT-262K-2026.10.05 (modelo base) | 67B totales (A2B activos), misma arquitectura | 262.144 tokens | 5,94% | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma familia o tamano con datos de rendimiento que permitan una comparativa adicional.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor advierte explicitamente que el modelo no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; su uso en produccion es bajo riesgo del usuario.
- Restriccion no comercial: los pesos se publican bajo OpenMDW 1.1, pero los datos de entrenamiento son CC BY-NC 4.0, por lo que el modelo no puede usarse con fines comerciales.
- Rendimiento degradado frente al modelo base: en todos los benchmarks reportados (IMO-AnswerBench, IMO-ProofBench, HealthBench, SWE-bench Pro V2, PaperBench Code-Dev, Terminal-Bench 2.1 y SWE-bench Science) las puntuaciones son iguales o inferiores a las del modelo base, lo que sugiere olvido de capacidades al especializar solo en `deepswe`.
- SWE-bench Science con 0,00%: el modelo no resuelve ninguna de las 472 evaluaciones de esa tarea.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; dado el caracter de artefacto de investigacion, debe asumirse riesgo no mitigado.
- Contexto: la ventana es de 262.144 tokens en entrenamiento, pero las evaluaciones agenticas se ejecutaron a 132k y las de matematicas a 131k, por lo que el rendimiento a contexto completo no esta validado en los benchmarks reportados.
- Cuantizaciones: no se publican pesos cuantizados (GGUF, GPTQ, AWQ), lo que limita el despliegue en hardware de consumo.
- Trazabilidad: las puntuaciones dependen de protocolos concretos (harness Pi a 132k, juez Qwen 3.8 27B para IMO, flujo de presupuesto de finalizacion a 131k); diferencias de protocolo respecto a la implementacion de referencia estan documentadas en el issue #134.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-SFTScale134-RicardoOlmedo-DeepSWE-n6177
- Modelo base: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05/tree/ac60d9401820953943f5a56e06f36e13c86b12d6
- Dataset de entrenamiento: https://huggingface.co/datasets/ricdomolm/deepseek-synthetic/tree/68135eb233746d430197a9cc2da295a4e4409857
- Estudio de escalado de datos y resultados: https://github.com/marin-community/marin-logbooks/issues/134
