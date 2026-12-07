# SavioAonz/medscribe-models

## Resumen

medscribe-models es un repositorio de modelos de reconocimiento automatico del habla (ASR) orientados a dictado medico, concretamente a la redaccion de informes de radiologia. Lo publica SavioAonz y lo mantiene Pixray como backend del producto Pixcribe, una aplicacion de escritorio de dictado offline para Windows, macOS y Linux. El repositorio no contiene un modelo unico, sino un conjunto de artefactos en formato GGUF: una version afinada de Google MedASR (en precision F32, F16 y Q8_0), la version original sin afinar de MedASR, el modelo general en ingles Parakeet Unified 0.6B de NVIDIA en Q8_0 y dos modelos de lenguaje KenLM de 6-gramas para fusion superficial durante la decodificacion.

El modelo principal, `medasr-finetuned-F32.gguf`, parte de google/medasr, un modelo ASR especializado en terminologia medica, y se ha afinado mediante LoRA de rango 16 sobre las capas de atencion y feed-forward, con datos sinteticos de dictado radiologico generados por text-to-speech (incluyendo voces de ingles indio y puntuacion dictada como "comma" o "period"). El objetivo es reducir errores en epónimos radiologicos y terminos RadLex, un punto debil tipico de los ASR generalistas.

El interes actual del repositorio radica en su enfoque de despliegue: pesos cuantizados en GGUF ejecutables con transcribe.cpp, decodificacion CTC con busqueda beam por prefijos y fusion superficial con KenLM, todo ello sin conexion a red. Es un caso practico de ASR de dominio especializado empaquetado para inferencia local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basada en MedASR (Google), decodificacion CTC con prefix beam search y KenLM shallow fusion; Parakeet Unified 0.6B como modelo general auxiliar |
| Parametros totales | 105.316.112 (medasr, segun safetensors); Parakeet Unified 0.6B: aproximadamente 0,6 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (HAI-DEF) para MedASR y lm_6.kenlm; RadLex License 2.1 para radiology_6.kenlm; CC BY 4.0 para Parakeet |
| Formato de pesos | GGUF (ejecutables con transcribe.cpp); safetensors en el modelo base google/medasr |

## Arquitectura y entrenamiento

MedASR es un modelo de reconocimiento del habla especializado en dominio medico desarrollado por Google, distribuido bajo los terminos HAI-DEF. La conversion a GGUF la realiza handy-computer y la version afinada parte de esa conversion. El fine-tune de Pixray aplica LoRA de rango 16 sobre las capas de atencion y feed-forward, y posteriormente fusiona los adaptadores en los pesos base. El entrenamiento se hizo exclusivamente con datos sinteticos de dictado radiologico generados por sintesis de voz, sin datos de pacientes, lo que evita problemas de privacidad pero limita la variabilidad acustica real.

La inferencia combina el modelo acustico con dos modelos de lenguaje de 6-gramas mediante shallow fusion: `lm_6.kenlm` (copia sin modificar del modelo de estilo de informe de Google) y `radiology_6.kenlm` (construido por Pixray con terminos RadLex de la RSNA). La mezcla es `0.8 x lm_6.kenlm + 0.2 x radiology_6.kenlm`, con beam 8, alpha 0.5 y beta 1.5. La decodificacion usa CTC prefix beam search sobre transcribe.cpp. El repositorio incluye tambien Parakeet Unified 0.6B en Q8_0 como modelo general en ingles con capacidad de streaming, sin reentrenamiento, solo reconvertido a 8 bits.

## Capacidades

- Transcripcion de voz a texto en ingles para dictado medico y radiologico.
- Reconocimiento mejorado de epónimos radiologicos y terminos RadLex gracias al fine-tune y al KenLM especifico.
- Manejo de puntuacion dictada explicitamente ("comma", "period").
- Decodificacion offline, sin dependencia de servicios en la nube.
- Modelo general en ingles con streaming mediante Parakeet Unified 0.6B (Q8_0).
- Integracion con transcribe.cpp para ejecucion local multiplataforma.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Dictado de informes de radiologia en entorno clinico o de investigacion: el modelo transcribe dictado en ingles y corrige epónimos y terminos RadLex mediante la fusion de KenLM, lo que reduce el tiempo de redaccion frente a un ASR generalista.
- Aplicacion de escritorio offline: Pixcribe descarga los GGUF de este repositorio en el primer uso y ejecuta la inferencia localmente, lo que permite trabajar sin conexion y sin enviar audio a terceros.
- Prototipado de asistentes de dictado medico: los desarrolladores pueden integrar transcribe.cpp y los GGUF para construir sus propias herramientas de transcripcion especializada sin entrenar desde cero.
- Evaluacion de ASR de dominio: el repositorio permite comparar directamente MedASR original frente a la version afinada con los mismos KenLM, util para estudiar el efecto del fine-tune en terminologia especializada.
- Transcripcion general en ingles con streaming: usando Parakeet Unified 0.6B Q8_0 se puede cubrir dictado no medico o audio general dentro de la misma aplicacion.
- Investigacion en reconocimiento de habla con modelos de lenguaje externos: la combinacion de CTC con shallow fusion KenLM sirve como banco de pruebas para experimentos de decodificacion.
- Despliegue en hardware modesto: los ficheros Q8_0 (122 MB para MedASR, 697 MB para Parakeet) permiten ejecutar ASR en equipos de escritorio sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones internas de Pixcribe con el modelo F32, expresadas como word error rate (WER) y porcentaje de epónimos radiologicos escritos correctamente:

| Configuracion | 50 grabaciones humanas (WER / epónimos) | 300 clips sinteticos reservados (WER / epónimos) |
|---|---|---|
| MedASR original + lm_6 | 8,67% / 10% | 6,69% / 62% |
| MedASR original + ambos LM | 7,92% / 10% | no disponible |
| Fine-tuned + ambos LM | 8,07% / 80% | 1,41% / 95% |

El propio autor advierte que el conjunto humano de 50 clips es una comprobacion de sanidad, no un benchmark. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y al tratarse de un modelo ASR no aplican.

## Requisitos de hardware

- VRAM estimada: muy baja; los ficheros van de 122 MB (Q8_0) a 402 MB (F32) para MedASR, mas 672 MB para lm_6.kenlm y 45 MB para radiology_6.kenlm. El conjunto completo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; dada la escala, cualquier GPU con al menos 2-4 GB de memoria libre es suficiente. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas actuales (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transcribe.cpp (unica libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medscribe-models (medasr-finetuned) | 105,3 M | en | HAI-DEF | GGUF | Fine-tune radiologico con KenLM especifico |
| google/medasr (original) | 105,3 M | en | HAI-DEF | safetensors / GGUF | Base sin fine-tune; menor acierto en epónimos (10% frente a 80%) |
| nvidia/parakeet-unified-en-0.6b | aprox. 0,6 B | en | CC BY 4.0 | GGUF (Q8_0) | ASR general con streaming, incluido en el mismo repositorio |
| Whisper (variantes) | no disponible en la informacion | multilingue | no disponible en la informacion | no disponible en la informacion | No se aportan datos comparativos |

La comparacion mas directa y con datos es MedASR original frente a la version afinada, ambos con los mismos KenLM: la mejora en epónimos radiologicos pasa del 10% al 80% en grabaciones humanas y del 62% al 95% en clips sinteticos, con un WER similar en el conjunto humano (8,67% frente a 8,07%).

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- El fine-tune se entreno con datos sinteticos de text-to-speech, sin datos de pacientes; el rendimiento en audio real puede diferir del reportado en clips sinteticos.
- El conjunto de evaluacion humano es muy pequeno (50 clips) y el autor lo califica de comprobacion de sanidad, no de benchmark.
- Riesgo de alucinacion y de errores en terminologia no cubierta por el KenLM radiologico.
- Licencia HAI-DEF con restricciones de uso; no esta pensada para uso clinico sin validacion adecuada y autorizacion regulatoria cuando corresponda.
- radiology_6.kenlm incorpora terminos RadLex bajo RadLex License 2.1 y no esta respaldado por la RSNA.
- Parakeet se distribuye bajo CC BY 4.0, lo que exige atribucion.
- Dependencia de transcribe.cpp como unica libreria de inferencia declarada; el ecosistema de despliegue es mas limitado que el de llama.cpp o vLLM.
- No dispone de tool calling, agentes ni razonamiento; no debe usarse como modelo de lenguaje general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SavioAonz/medscribe-models
- Modelo base MedASR: https://huggingface.co/google/medasr
- Conversion GGUF de MedASR: https://huggingface.co/handy-computer/medasr-gguf
- Modelo base Parakeet: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Conversion GGUF de Parakeet: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
