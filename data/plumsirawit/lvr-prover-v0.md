# plumsirawit/LVR-Prover-v0

## Resumen

LVR-Prover v0 es la primera publicacion del proyecto learned-variable-recurrence (LVR, autor plumsirawit) y agrupa doce politicas de generacion de tacticas para Lean 4 entrenadas sobre datos de demostraciones de Mathlib. Cada modelo recibe un goal state de Lean 4 y emite la siguiente tactica caracter a caracter (vocabulario de 431 caracteres mas 4 tokens especiales), y se usa como politica dentro de una busqueda best-first en la que Lean verifica cada demostracion completa. El paquete contiene seis arquitecturas con dos semillas de entrenamiento cada una, todas con el mismo presupuesto de datos y computo.

El experimento, denominado Programme C, compara politicas recurrentes (que reutilizan un conjunto pequeno de bloques varias veces por token) con politicas densas de la misma profundidad efectiva y computo de entrenamiento. Los modelos van de 21 M a 84 M de parametros, con anchuras de 640 y 896, atencion RoPE con dimension de cabeza 64, embeddings atados y pre-LN. La longitud de entrada esta fijada a nivel de contrato de codificacion: 1.200 caracteres de goal, separador, hasta 192 caracteres de tactica y EOS.

Es relevante ahora porque publica de forma abierta pesos, codigo de carga y un protocolo de evaluacion reproducible sobre miniF2F, y porque documenta un resultado negativo/ no concluyente: las politicas recurrentes no superan de forma clara a las densas emparejadas en Valid. El autor advierte explicitamente de que son modelos de investigacion pequenos y no provers competitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con pre-LN, atencion RoPE (head dim 64), embeddings atados; variantes recurrentes en profundidad (prelude + 2 bloques compartidos x 3 + coda, 8 aplicaciones por token) y densas; variante G4 con mascara de atencion de estructura de parentesis de banda 16 sobre posiciones de goal |
| Parametros totales | R-LN-21M: 21.286.784; D8-42M: 42.291.328; R-LN-42M: 42.188.160; D4-42M: 42.186.368; G4-42M: 42.186.368; D8-84M: 83.981.184 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Entrada fija por contrato: 1.200 caracteres de goal + SEP + hasta 192 caracteres de tactica + EOS |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (nivel caracter sobre sintaxis de Lean 4) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32) + config.json + vocab.json |

## Arquitectura y entrenamiento

Los doce modelos comparten un decoder base con bloques pre-LN, atencion con RoPE y dimension de cabeza 64, y embeddings atados de vocabulario de 431 caracteres mas cuatro tokens especiales (PAD 0, SEP 1, EOS 2, UNK 3). Las ramas recurrentes usan un preludio, dos bloques de nucleo compartidos aplicados tres veces cada uno y una coda, lo que da ocho aplicaciones de bloque por token con la parametrizacion de 21 M; durante el entrenamiento la profundidad de recurrencia r se muestrea como 1 + Poisson(2), con tope en 6, y la evaluacion se hace a r = 3. La variante G4-42M anade a D4-42M una mascara de atencion de banda 16 que modela la estructura de parentesis sobre las posiciones del goal.

El entrenamiento usa 4 pasadas sobre 1.160.027 filas (estado, tactica) de Mathlib (LVR-FormalMath v0.3.2, cuyo contenido de Mathlib se publico como v0.4), con 72.502 actualizaciones, AdamW (0.9, 0.95, weight decay 0.01), learning rate pico 3e-4, 1.000 pasos de warm-up y decaimiento coseno hasta 0,55x, con batch de 64 filas. La toolchain de generacion de datos fue Lean 4.37.0-rc2 con Mathlib `0c200c9b`. La perdida cubre unicamente los caracteres de tactica y el token EOS. No se informa de RLHF ni de DPO en la model card.

## Capacidades

- Generacion de texto autoregresiva a nivel de caracter para sintaxis de Lean 4.
- Generacion de tacticas a partir de un goal state, actuando como politica de un buscador best-first externo.
- Profundidad de recurrencia configurable en las variantes recurrentes (entrenadas con r entre 1 y 6, evaluadas a r = 3).
- Modelado de estructura de parentesis mediante mascara de atencion especifica en la variante G4-42M.
- Integracion con verificacion formal: cada prueba solo se acepta si Lean valida el archivo completo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, razonamiento multi-paso fuera del bucle de busqueda ni multilingueismo general.

## Casos de uso

- Busqueda de tacticas en demostracion interactiva: usar el modelo como politica de un best-first search con presupuesto de 8 pasos para proponer candidatos de tactica que Lean valida despues, tal como se hace en la evaluacion sobre miniF2F.
- Experimentacion academica sobre profundidad recurrente: comparar R-LN-21M con D8-42M bajo el mismo contrato de codificacion (`encoder_metadata.json`) para estudiar eficiencia de parametros frente a profundidad efectiva.
- Investigacion en politicas a nivel de caracter para lenguajes formales: reutilizar el formato goal + SEP + tactica + EOS para entrenar o evaluar variantes sobre otros conjuntos de Mathlib.
- Analisis de sensibilidad a la mascara de atencion: comparar D4-42M y G4-42M para medir el efecto de la mascara de banda 16 sobre parentesis en el numero de teoremas probados.
- Banco de pruebas de harness de evaluacion: los modelos y sus checksums SHA256 permiten reproducir un baseline de miniF2F con semillas de busqueda 41 y 42 y comparar nuevos sistemas de busqueda.
- Estudio de variabilidad por semilla: el par de semillas por arquitectura (diferencias de hasta varios puntos porcentuales en Test) sirve para estimar el ruido de entrenamiento al disenar comparativas de modelos pequenos.
- Docencia en demostracion automatica formal: usar los modelos como ejemplo de pipeline completo goal -> tactica -> verificacion Lean en un entorno de investigacion con modelos de 21 M a 84 M.

## Benchmarks y rendimiento

Evaluacion sobre miniF2F con busqueda best-first de presupuesto 8, dos semillas de busqueda (41 y 42), 488 busquedas por modelo, verificacion completa en Lean 4.24 con miniF2F-lean4 `5746b7d6`.

| Modelo | miniF2F Valid | miniF2F Test |
|---|---:|---:|
| R-LN-21M-seed1 | 99/488 (20,3 %) | 89/488 (18,2 %) |
| R-LN-21M-seed2 | 81/488 (16,6 %) | 94/488 (19,3 %) |
| D8-42M-seed1 | 86/488 (17,6 %) | 72/488 (14,8 %) |
| D8-42M-seed2 | 87/488 (17,8 %) | 85/488 (17,4 %) |
| R-LN-42M-seed1 | 92/488 (18,9 %) | 82/488 (16,8 %) |
| R-LN-42M-seed2 | 72/488 (14,8 %) | 88/488 (18,0 %) |
| D4-42M-seed1 | 82/488 (16,8 %) | 69/488 (14,1 %) |
| D4-42M-seed2 | 84/488 (17,2 %) | 83/488 (17,0 %) |
| G4-42M-seed1 | 79/488 (16,2 %) | 81/488 (16,6 %) |
| G4-42M-seed2 | 85/488 (17,4 %) | 72/488 (14,8 %) |
| D8-84M-seed1 | 83/488 (17,0 %) | 64/488 (13,1 %) |
| D8-84M-seed2 | 75/488 (15,4 %) | 68/488 (13,9 %) |

Segun el informe del proyecto, en Test las ramas recurrentes van por delante de sus densas emparejadas, mientras que en Valid todos los contrastes preregistrados caen dentro de +/-0,7 puntos; la comparacion se califica como no concluyente. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el mayor de los modelos tiene 83.981.184 parametros, aproximadamente 336 MB en fp32; el archivo del repositorio ocupa 2,2 GB e incluye los doce modelos y sus ficheros auxiliares.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para cargar los pesos en fp32; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con mas de 1 GB de VRAM, dado el tamano de los modelos.
- Opciones de despliegue: los pesos se cargan con PyTorch y safetensors mediante los ficheros `code/train_tacgen.py` y `code/programme_c_model.py` incluidos en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay versiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Resultado miniF2F | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LVR-Prover v0 (R-LN-21M) | 21,3 M | char-level, recurrencia en profundidad, busqueda best-first | 99/488 Valid, 89/488 Test (seed1) | Apache-2.0 | Hugging Face |
| LVR-Prover v0 (D8-42M) | 42,3 M | char-level, 8 bloques densos | 86-87/488 Valid, 72-85/488 Test | Apache-2.0 | Hugging Face |
| LVR-Prover v0 (D8-84M) | 84,0 M | char-level, 8 bloques densos, anchura 896 | 75-83/488 Valid, 64-68/488 Test | Apache-2.0 | Hugging Face |
| Otros provers Lean 4 open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan en la informacion disponible datos de modelos externos comparables; las comparaciones significativas dentro de este paquete son las de las seis arquitecturas entre si.

## Limitaciones y advertencias

- El autor declara explicitamente que son modelos de investigacion pequenos y no provers competitivos; los porcentajes en miniF2F estan entre el 13,1 % y el 20,3 %.
- El experimento principal (recurrente frente a denso) se reporta como no concluyente: en Valid todos los contrastes preregistrados caen dentro de +/-0,7 puntos.
- Alta varianza entre semillas: por ejemplo, D8-42M pasa de 72/488 a 85/488 en Test y R-LN-42M de 82/488 a 88/488, por lo que las diferencias pequenas no son fiables.
- El modelo solo genera tacticas; sin el buscador best-first y sin Lean como verificador no produce demostraciones completas.
- Entrada truncada a un contrato fijo (1.200 caracteres de goal, 192 de tactica), lo que limita goals extensos.
- Modelado a nivel de caracter: no se informa de capacidades multilingues ni de generalizacion fuera de sintaxis de Lean 4.
- Riesgo de alucinacion de tacticas invalidas o inexistentes en Mathlib; se mitiga parcialmente con la verificacion por Lean.
- Requiere reproducir la toolchain de datos (Lean 4.37.0-rc2, Mathlib `0c200c9b`) y el harness de evaluacion (Lean 4.24, miniF2F-lean4 `5746b7d6`) para comparaciones validas.
- No se han publicado datos de sesgo, latencia, throughput ni cuantizaciones.
- Licencia Apache-2.0 en pesos y datos derivados de Mathlib (tambien Apache-2.0); no se indican restricciones adicionales de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/plumsirawit/LVR-Prover-v0
- Proyecto learned-variable-recurrence (GitHub): https://github.com/plumsirawit/learned-variable-recurrence
- Informe de Programme C sobre miniF2F: https://github.com/plumsirawit/learned-variable-recurrence/blob/main/reports/science_v2/programme_c/minif2f_pretrained_report.md
- Dataset: https://huggingface.co/datasets/plumsirawit/LVR-FormalMath-v0.4
- Ficheros incluidos en el repo: `encoder_metadata.json`, `code/train_tacgen.py`, `code/programme_c_model.py`, `SHA256SUMS`
