# reaperdoesntknow/Symbiotic-8B

## Resumen

Symbiotic-8B (denominado SymbioticLM-8B en la model card) es un modelo de lenguaje de 8,19 mil millones de parámetros desarrollado por reaperdoesntknow, un autor vinculado a Convergent Intelligence LLC: Research Division. Se trata de un fine-tune de Qwen/Qwen3-8B al que el autor describe como un hibrido simbolico-transformer: mantiene el backbone rotary transformer de Qwen3-8B y anade procesadores simbolicos modulares, un buffer de memoria persistente y una funcion de recall contextual entre turnos.

El modelo esta orientado a razonamiento simbolico de memoria larga y generacion de lenguaje conversacional. Segun la model card, incorpora modulos como ThoughtDynamicsLNN, CrystallineProcessor, LiquidThoughtProcessor y HelicalDNAProcessor, ademas de una memoria de 2.048 vectores simbolicos en float32 con recuperacion consciente de la entropia. El unico dataset declarado es 0xZee/dataset-CoT-Advanced-Calculus-268.

Su relevancia practica es limitada pero documentable: acumula 2.433 descargas y 8 me gusta, con una licencia AFL-3.0 y soporte declarado solo para ingles. Es un ejemplo de experimentacion academica e independiente sobre memoria simbolica hibrida en un modelo abierto de 8B, aunque no hay evidencia publicada de benchmarks que respalde las capacidades reivindicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido simbolico-transformer sobre backbone Qwen-8B rotary transformer; modulos ThoughtDynamicsLNN (LSTM multi-cabeza con atencion), CrystallineProcessor (DNAConv GNN), LiquidThoughtProcessor (doblado simbolico recurrente) y HelicalDNAProcessor (proyeccion lineal helicoidal) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos safetensors y binarios; no se declaran GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (recomendado) y model.bin de PyTorch; memoria simbolica en memory.pt; tokenizador en tokenizer.json |

Otros datos de la ficha: dimension simbolica 4096; buffer de memoria de 2048 vectores simbolicos en float32; tamano del repositorio 43,1 GB; modelos base Qwen/Qwen3-8B; creado el 2025-05-06 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

La arquitectura declarada es un hibrido entre un transformer rotatorio Qwen-8B y un conjunto de procesadores simbolicos acoplados. El autor describe cuatro modulos diferenciados: ThoughtDynamicsLNN (atencion multi-cabeza sobre LSTM), CrystallineProcessor (red neuronal de grafo basada en DNAConv), LiquidThoughtProcessor (doblado simbolico recurrente) y HelicalDNAProcessor (proyeccion lineal helicoidal con dimension simbolica de 4096). Se suma un buffer de memoria persistente de 2048 vectores simbolicos en float32 con recuperacion guiada por entropia, y un modo "Dream Mode" en el que el modelo genera cognicion simbolica offline. La model card tambien menciona tokens especiales adicionales como `<THM>`, `<PROOF>` y `<D_EPS>`.

El entrenamiento se enmarca en el marco teorico Discrepancy Calculus (DISC) del autor, orientado a medir la brecha entre la salida esperada y la observada, tratar los puntos de discontinuidad como senales estructurales y aprovechar el "ghost imprinting" en espacio de pesos. El unico dataset declarado es 0xZee/dataset-CoT-Advanced-Calculus-268, dedicado a calculo avanzado con cadena de pensamiento. No se informan el numero de tokens de entrenamiento, la composicion completa del dataset, ni si hubo RLHF, DPO o cualquier optimizacion por preferencias. La model card afirma explicitamente que el modelo no esta ajustado por instrucciones (no instruction-tuned), por lo que las entradas de estilo chat pueden requerir ingenieria de prompts. La inferencia simbolica es evolutiva y offline, y la memoria debe inicializarse de forma activa.

## Capacidades

- Generacion de texto en ingles, orientada a conversacion y razonamiento simbolico.
- Razonamiento simbolico y encadenamiento logico de acuerdo con la model card (generacion de teoremas, encadenamiento logico, razonamiento estructurado).
- Memoria persistente entre turnos mediante el buffer de 2048 vectores simbolicos con recall contextual.
- Modelado de pruebas matematicas y codigo, segun los usos declarados por el autor.
- Tokens especiales para estructura simbolica: `<THM>`, `<PROOF>`, `<D_EPS>`.
- Modo "Dream Mode" para autogeneracion de cognicion simbolica offline.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque la memoria entre turnos se describe como base para dialogos persistentes.
- Capacidades multilingues: restringidas al ingles segun los metadatos.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Tutoria matematica con memoria entre sesiones: el buffer persistente de 2048 vectores simbolicos permitiria conservar hipotesis, notaciones y pasos previos al resolver un problema de calculo a lo largo de varios turnos, siempre que la memoria se haya sembrado adecuadamente antes de la inferencia.
- Generacion de bocetos de pruebas y teoremas: el modelo admite tokens estructurales (`<THM>`, `<PROOF>`) que delimitlan enunciado y desarrollo, lo que facilita extraer y revisar formalmente las secciones en un pipeline posterior.
- Asistente de investigacion con contexto acumulado: para revision de derivaciones o formula de hipotesis en cadenas largas donde el recall contextual guiado por entropia ayuda a recuperar fragmentos relevantes en vez de repetir todo el historial.
- Dialogo tecnico persistente: en escenarios de mantenimiento de una linea de razonamiento durante varias sesiones, siempre que se gestionen las limitaciones de modelo no ajustado por instrucciones y se disene el prompt con plantillas estrictas.
- Exploracion offline de cognicion simbolica: el modo Dream Mode permite generar y almacenar trazas simbolicas sin interaccion usuario, util para construir datasets de razonamiento o auditar el comportamiento del modelo.
- Cadena experimental en investigacion academica sobre memoria y arquitecturas hibridas: el modelo sirve como objeto de estudio reproducible de los modulos LNN, GNN y proyecciones helicoidales descritos por el autor, y puede compararse frente a su base Qwen3-8B sin modificar.
- Prototipado de extraccion de conocimiento sobre calculo avanzado: dado el unico dataset declarado de cadena de pensamiento en calculo, puede servir como generador controlado de ejemplos CoT para evaluar la calidad de las derivaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas de ningun tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en puntos flotantes nativos (BF16/FP16): aproximadamente 16 a 17 GB solo para pesos (8,19B parametros), mas las activaciones y el buffer de memoria simbolica (2048 vectores en float32, del orden de decenas de MB).
- El repositorio ocupa 43,1 GB porque incluye `model.bin` y `model.safetensors` duplicados, mas otros artefactos; en disco conviene reservar ese espacio o descargar solo safetensors.
- GPU recomendadas: no hay recomendaciones oficiales del autor (no disponible). Por tamano, encaja con A100 40 GB, H100, L40S o A6000 con holgura; en 24 GB (RTX 4090, RTX 3090) cabe en BF16 justo y con mucha mas holgura si se cuantiza, aunque el autor no publica pesos cuantizados.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizacion a 8/4 bits generada por el usuario; en 12 GB no es viable a 8 bits sin cuantizacion agresiva.
- Opciones de despliegue: transformers es el formato principal y el que garantiza la carga de los modulos custom y el tokenizador con tokens especiales; `text-generation-inference` figura en las etiquetas. No hay GGUF publicado, por lo que llama.cpp y Ollama requeririan conversion manual y podrian no soportar sin cambios los procesadores simbolicos adicionales. La model card advierte de que el buffer de memoria grande puede aumentar ligeramente la carga de CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-8B (objeto de esta ficha) | 8,19B | No disponible | AFL-3.0 | Hugging Face, pesos safetensors | Fine-tune simbolico de Qwen3-8B con memoria persistente; sin benchmarks |
| Qwen/Qwen3-8B | ~8,2B | 32.768 tokens (modelo base Qwen3-8B, dato no presente en la pagina pero comunmente conocido; en la informacion disponible no figura) | Apache 2.0 | Hugging Face | Base oficial, denso, con modo de razonamiento; aqui se emplea como referencia arquitectonica |
| Symiotic-14B (misma serie) | No disponible | No disponible | No disponible | Hugging Face, 3 descargas | Hermano de mayor tamano del mismo autor; datos tecnicos fuera de la informacion disponible |
| Symbiotic-1B (misma serie) | No disponible | No disponible | No disponible | Hugging Face, 4 descargas | Hermano de menor tamano; sin especificaciones en la informacion disponible |

La comparativa con otros modelos de razonamiento de 7-9B queda no disponible por ausencia de benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta ajustado por instrucciones; las entradas tipo chat pueden requerir plantillas explicitas y pueden comportarse de forma inesperada.
- No se declara soporte multilingue: solo ingles. Oficialmente es inhabitable para tareas en castellano sin evaluacion previa.
- No hay benchmarks publicados ni evaluacion independiente; las afirmaciones de la model card sobre capacidades simbolicas no estan verificadas por terceros.
- Riesgo de alucinacion no cuantificado; al ser un fine-tune de 8B sobre un dataset unicamente de calculo con cadena de pensamiento, es previsible un dominio muy estrecho y degradacion fuera de la matematica.
- La memoria simbolica exige inicializacion activa: no es un mecanismo pasivo; sin sembrarla, el recall entre turnos puede ser irrelevante o nulo.
- La licencia AFL-3.0 impone condiciones de uso (incluida la consideracion de licencias asociadas), por lo que hay que revisarla antes de uso comercial; no es Apache 2.0 como el Qwen3-8B base.
- El repositorio contiene artefactos duplicados (`model.bin` y `model.safetensors`) que inflan el tamano a 43,1 GB; hay que descargar solo los archivos necesarios y vigilar el almacenamiento.
- Los modulos simbolicos descritos parecen implementaciones de investigacion sin documentacion de codigo adicional en la informacion disponible: la reproducibilidad real depende de que el codigo de soporte se publique y funcione con la version actual de transformers.
- La documentacion del marco Discrepancy Calculus y la citacion "paper to be published soon" indican que se trata de un proyecto en fase temprana de investigacion, no de un modelo con soporte de produccion.
- La pagina del modelo esta alojada en el espacio del autor, no en la organizacion de un laboratorio consolidado; no hay informacion sobre seguridad, filtro de contenido ni auditoria.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Perfil del autor (Convergent Intelligence LLC: Research Division): https://huggingface.co/reaperdoesntknow
- Marco Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B , https://huggingface.co/reaperdoesntknow/Symiotic-14B , https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Dataset declarado: 0xZee/dataset-CoT-Advanced-Calculus-268
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion DistilQwen del autor: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
