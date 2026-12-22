# open-athena/Grug-67B-A2B-SFTScale134-RicardoOlmedo-Synthetic-n91630

## Resumen

Grug-67B-A2B-SFTScale134-RicardoOlmedo-Synthetic-n91630 es un ajuste fino (SFT) del modelo base open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05, desarrollado por open-athena dentro de la familia Marin. Se trata de un modelo de mezcla de expertos (MoE) de 67.078.882.816 parametros totales con 26 capas, 256 expertos y enrutamiento top-4, ventana de contexto de 262.144 tokens y vocabulario de 128.256 tokens.

El modelo corresponde a la fase 3 (brazo de mayor dosis) de un estudio de escalado de datos de SFT agentico dentro de una misma receta, documentado en marin-community/marin-logbooks#134. Se entreno sobre 91.630 trayectorias completas procedentes de siete splits de la release DeepSeek Synthetic, orientadas a razonamiento de cadena larga y tareas agenticas en seis benchmarks objetivo (healthbench, imo_answerbench, imo_proofbench, deepswe, swebench_pro, swebench_science y paperbench).

Es relevante como artefacto de investigacion sobre escalado de datos SFT: el checkpoint step-459 muestra mejoras notables frente al modelo base en los benchmarks objetivo, aunque el propio autor advierte de que no ha sido probado ni evaluado exhaustivamente y de que no es necesariamente seguro para produccion. Ademas, la restriccion no comercial del dataset de entrenamiento (CC BY-NC 4.0) se hereda al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Grug MoE), 26 capas, 256 expertos, enrutamiento top-4 |
| Parametros totales | 67.078.882.816 |
| Parametros activos | A2B (aproximadamente 2B activos segun la nomenclatura del modelo; cifra exacta no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (pesos exportados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 para los pesos; restriccion no comercial heredada del dataset (CC BY-NC 4.0) |
| Formato de pesos | Safetensors (39 shards BF16), tokenizer, config.json, generation_config.json |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo Grug con 26 capas, 256 expertos y enrutamiento top-4, con 67.078.882.816 parametros totales y contexto de 262.144 tokens. La nomenclatura A2B indica un regimen de aproximadamente 2B parametros activos por token. El vocabulario es de 128.256 tokens y la exportacion incluye stop ids [128001, 128009] con los valores de muestreo por defecto de Marin (do_sample: true, temperature: 0.6, top_p: 0.95).

El entrenamiento es un SFT sobre el modelo base open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05 (revision ac60d9401820953943f5a56e06f36e13c86b12d6) usando 91.630 trayectorias completas del dataset ricdomolm/deepseek-synthetic (revision 68135eb233746d430197a9cc2da295a4e4409857): healthbench 51.056, imo_answerbench 13.128, imo_proofbench 11.329, deepswe 6.177, swebench_pro 4.900, swebench_science 3.408 y paperbench 1.632. La receta (identica en todas las dosis de la fase 3) usa 459 actualizaciones (ceil(91.630 / 200)), lotes de 256 secuencias de 262.144 tokens, optimizador Grug MoE MuonH con lr 5e-5, momentum 0.95 Nesterov, cinco pasos quinticos, betas 0.9062 / 0.95, sin weight decay, sin gradient clipping y schedule constante. La perdida se calcula solo sobre turnos del asistente, con z-loss 1e-4 y multiplicador de lr para tokens especiales de 5.66. El empaquetado admite hasta 256 documentos por secuencia. Se entreno con 128 H100 (16 nodos x 8) en precision bf16.

## Capacidades

- Generacion de texto con razonamiento de cadena larga (long-chain-of-thought), orientado a trayectorias extensas de hasta 262.144 tokens.
- Capacidades agenticas y de resolucion de tareas de ingenieria de software (SWE): el modelo se entreno especificamente sobre trayectorias agenticas de deepswe, swebench_pro, swebench_science y paperbench.
- Razonamiento matematico y de demostracion: los splits imo_answerbench e imo_proofbench aportan trayectorias de resolucion y demostracion.
- Capacidades de dominio sanitario: el split healthbench representa mas de la mitad de las trayectorias (51.056 de 91.630).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas soportados.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre escalado de datos SFT: el modelo es un artefacto experimental de la fase 3 del estudio de escalado de datos agenticos; se usaria para reproducir o comparar dosis de datos dentro de la misma receta (marin-community/marin-logbooks#134).
- Evaluacion de trayectorias agenticas en SWE: con contexto de 262.144 tokens y entrenamiento especifico en deepswe y swebench_pro, puede emplearse en experimentos de resolucion de incidencias de repositorio con cadenas de razonamiento largas.
- Razonamiento matematico de competicion: los splits de IMO-AnswerBench e IMO-ProofBench lo hacen adecuado para experimentos de resolucion y demostracion matematica en entornos de investigacion.
- Experimentos de dominio sanitario: el gran volumen de trayectorias healthbench (51.056) lo hace candidato para estudios academicos sobre razonamiento en salud, siempre dentro del uso no comercial.
- Analisis de datos sinteticos de razonamiento: util para estudiar como el SFT sobre datos sinteticos de cadena larga transfiere a benchmarks objetivo frente al modelo base.
- Generacion de codigo en pipelines de investigacion: puede integrarse via transformers con los stop ids y parametros de muestreo de generation_config.json para tareas de generacion de codigo con contexto muy largo, en entornos no comerciales.
- Evaluacion comparativa de checkpoints: sirve como referencia de dosis alta en estudios de ablacion de datos (step-459 frente a dosis menores de la misma receta).

## Benchmarks y rendimiento

Resultados sellados de la fase 3 (#134), comparados con el modelo base (10/05 SFT). Entre parentesis, intentos puntuados/asignados. IMO-AnswerBench e IMO-ProofBench usan el flujo de presupuesto de finalizacion del autor a 131k de contexto con juez Qwen 3.8 27B; los cuatro benchmarks agenticos usan el harness Pi a 132k de contexto.

| Benchmark | Este modelo | Base (10/05 SFT) |
|---|---:|---:|
| IMO-AnswerBench (399x4) | 82,02% (1596/1596) | 64,29% (1596/1596) |
| IMO-ProofBench (60x8) | 60,27% (480/480) | 33,10% (480/480) |
| HealthBench (1.000) | 60,11% (999/1000) | 35,52% (1000/1000) |
| SWE-bench Pro V2 (642) | 43,15% (642/642) | 5,94% (640/642) |
| PaperBench Code-Dev (20x3) | 23,62% (60/60) | 0,67% (60/60) |
| Terminal-Bench 2.1 (89x5, held out) | 14,08% (433/445) | 4,20% (431/445) |
| SWE-bench Science (118x4) | 2,97% (470/472) | 0,00% (470/472) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 67.078.882.816 parametros totales en BF16, los pesos ocupan aproximadamente 134 GB (el repo pesa 134,2 GB), por lo que la inferencia en BF16 requiere al menos dos aceleradores de 80 GB o cuantizacion.
- GPU recomendadas: el entrenamiento se realizo con 128 H100 (16 nodos x 8) en bf16; para inferencia en BF16 se necesitan configuraciones multi-GPU tipo H100/A100 de 80 GB.
- Cabe en GPU consumer: no disponible; con 67B totales en BF16 no cabe en una GPU consumer, y no se han publicado pesos cuantizados en el repo.
- Opciones de despliegue: transformers (libreria declarada), con endpoints_compatible segun los tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grug-67B-A2B-SFTScale134-RicardoOlmedo-Synthetic-n91630 | 67.078.882.816 (MoE A2B) | 262.144 | Ver tabla de benchmarks (fase 3 #134) | OpenMDW 1.1 + restriccion no comercial (CC BY-NC 4.0) | Hugging Face, 36 descargas, 0 likes |
| open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05 (base) | 67.078.882.816 (MoE A2B) | 262.144 | Resultados base en la tabla de benchmarks | No disponible en la informacion proporcionada | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables externos en la informacion proporcionada; la unica comparacion documentada es frente al modelo base de la misma familia.

## Limitaciones y advertencias

- El autor declara explicitamente que es un artefacto de investigacion: no ha sido probado ni evaluado exhaustivamente y no es necesariamente seguro; su uso en produccion es bajo responsabilidad del usuario.
- Restriccion no comercial: el dataset de entrenamiento es CC BY-NC 4.0 con terminos de investigacion academica no comercial, y el modelo hereda esa restriccion; no puede usarse con fines comerciales.
- Riesgo de sobreajuste a los benchmarks objetivo: la mezcla de datos apunta directamente a las familias de benchmarks objetivo, por lo que las puntuaciones miden tanto ajuste a los splits como transferencia. Terminal-Bench 2.1 queda fuera del entrenamiento (held out) y su rendimiento es considerablemente menor (14,08%).
- Riesgo de alucinacion: no disponible de forma explicita en la informacion proporcionada, aunque es un riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponibles.
- Idioma: la model card no declara idiomas soportados, por lo que el comportamiento multilingue no esta documentado.
- Cobertura de evaluacion: algunas ejecuciones no completaron todos los intentos asignados (por ejemplo, 999/1000 en HealthBench, 433/445 en Terminal-Bench 2.1), lo que afecta a la comparabilidad de las cifras.
- Protocolo de evaluacion: los resultados dependen de harnesses y jueces especificos (Pi harness, juez Qwen 3.8 27B), con diferencias de protocolo respecto a la implementacion de referencia.
- Seguridad y cumplimiento: el autor pide uso seguro, etico y responsable, y cumplimiento de la legislacion aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-SFTScale134-RicardoOlmedo-Synthetic-n91630
- Modelo base: https://huggingface.co/open-athena/Grug-67B-A2B-Datakit-SFT-262K-2026.10.05/tree/ac60d9401820953943f5a56e06f36e13c86b12d6
- Dataset de entrenamiento: https://huggingface.co/datasets/ricdomolm/deepseek-synthetic/tree/68135eb233746d430197a9cc2da295a4e4409857
- Seguimiento del estudio (logbook #134): https://github.com/marin-community/marin-logbooks/issues/134
