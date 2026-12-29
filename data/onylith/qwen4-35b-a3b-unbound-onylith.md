# onylith/Qwen4-35B-A3B-Unbound-Onylith

## Resumen

Qwen4-35B-A3B-Unbound-Onylith es una conversion al formato propietario del motor Onylith del modelo Qwen4-35B-A3B-Unbound, version sin capa de seguridad del modelo Qwen4-35B-A3B desarrollado por Alibaba Cloud. La conversion la firma el usuario onylith, que no tiene relacion con Qwen ni con nokeep, los autores del modelo base y de la edicion sin censura respectivamente. El objetivo es ejecutar este MoE de 35.000 millones de parametros totales en Macs con chip de Apple y solo 16 GB de memoria unificada, leyendo desde el SSD las partes que no caben en memoria.

El modelo conserva la arquitectura MoE de Qwen4 (3.000 millones de parametros activos por token, segun el nombre A3B) y las capacidades de generacion de texto en ingles, chino y otros idiomas. La conversion aplica cuantizacion de 4 bits en expertos, tabla n-gram, pesos fijos y modelo borrador, con 8 y 16 bits en las capas mas sensibles, lo que reduce el peso total a 31,8 GB. Ademas se anaden un predictor de expertos (`ahead.bin`) y un modelo borrador (`qwen4-flash`) para acelerar la decodificacion mediante especulacion.

Es relevante ahora porque demuestra que un modelo MoE de esta escala puede ejecutarse en hardware de consumo Apple con 16 GB mediante paginacion en disco, aunque con la contrapartida de que los archivos solo funcionan con Onylith y no con llama.cpp, MLX ni Transformers. Se trata de una edicion sin censura, marcada como no apta para todas las audiencias, y no se ha medido con pruebas estandar la perdida de calidad derivada de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); 10.240 expertos en la conversion |
| Parametros totales | 35.000 millones (denominacion 35B del modelo base) |
| Parametros activos | 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits predominante; 8 bits en capas sensibles; 16 bits en matrices pequenas |
| Idiomas soportados | Ingles, chino y multilingue (segun metadatos); el texto en neerlandes se menciona como caso mas lento |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios propietarios de Onylith (`experts.bin`, `ngram.bin`, `fixed.bin`, `ahead.bin`, carpeta `qwen4-flash`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. La conversion de Onylith divide los pesos en cuatro componentes: `experts.bin` (18,1 GB, los 10.240 expertos a 4 bits), `ngram.bin` (11,5 GB, tabla n-gram a 4 bits), `fixed.bin` (1,9 GB, resto de pesos a 4 bits, 8 bits en las partes que mas importan y 16 bits en las matrices pequenas) y `ahead.bin` (42 MB, predictor de expertos que solo afecta a la velocidad). Se anade ademas `qwen4-flash` (0,2 GB), un modelo borrador a 4 bits que adivina palabras por adelantado para acelerar la generacion.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF, DPO u otros) ni las innovaciones tecnicas del modelo base Qwen4-35B-A3B. La edicion Unbound de nokeep elimina la capa de seguridad del modelo original. La conversion a Onylith se realizo desde la revision `3aaa02a2` del modelo de nokeep y la `c5a91526` del modelo borrador, y es reproducible con los scripts `tools/convert_qwen4.py` y `tools/convert_dflash.py` del repositorio de Onylith. La conversion es solo de texto: se excluyen las partes de vision y la cabeza de prediccion propia del modelo.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas.
- Razonamiento y conversacion multi-turno como modelo de lenguaje generalista.
- Ejecucion de instrucciones sin capa de seguridad ni rechazo por contenido, incluidas peticiones dañinas.
- Decodificacion especulativa mediante modelo borrador (`qwen4-flash`) para aumentar la velocidad.
- Prediccion de expertos (`ahead.bin`) para reducir latencias de carga desde SSD.
- Funcionamiento en Mac con chip de Apple (M2 o superior) con 16 GB de memoria mediante paginacion en disco.
- No dispone de vision, audio ni capacidad multimodal tras la conversion.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto local en Mac sin conexion: el modelo se ejecuta con Onylith en un iMac M4 de 16 GB a unos 65 tokens por segundo, lo que permite redactar textos largos sin enviar datos a la nube.
- Asistencia de programacion en local: al soportar modelos MoE de 35.000 millones de parametros en hardware de consumo, puede usarse como asistente de codigo en entornos aislados donde no se permite salida a internet, aunque la calidad tras la cuantizacion no esta medida con pruebas estandar.
- Prototipado de aplicaciones de IA generativa en macOS: los desarrolladores pueden integrar Onylith en herramientas nativas de Mac sin depender de MLX, llama.cpp o servicios externos, siempre que acepten el formato propietario.
- Generacion de contenido creativo sin restricciones de contenido: la edicion Unbound no aplica filtros de seguridad, por lo que es adecuada para investigacion sobre modelos sin alineacion y para evaluar riesgos de desalineacion.
- Evaluacion de tecnicas de paginacion en disco para MoE: el caso mide en la practica el compromiso entre memoria de 16 GB y 31,8 GB de pesos, y permite experimentar con predictores de expertos y modelos borrador.
- Procesamiento de prompts largos en local: la lectura de prompts de 4.100 tokens alcanza unos 400 tokens por segundo en un iMac M4, util para resumir documentos en un portatil sin GPU dedicada.
- Investigacion sobre censura y seguridad en LLM: al contrastar la version Unbound con la original, los investigadores pueden medir el efecto de eliminar la capa de seguridad, aunque sin benchmarks publicados en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo proporciona cifras de velocidad en un iMac M4 con 16 GB: unos 65 tokens por segundo en generacion (media de seis tareas; historias y texto en neerlandes bajan a 35-40 tokens por segundo) y unos 400 tokens por segundo al leer un prompt de 4.100 tokens. No se probo en otros Mac y no se midio con pruebas estandar la perdida de calidad por la cuantizacion.

## Requisitos de hardware

- Memoria: 16 GB de memoria unificada como minimo en Mac con chip de Apple (M2 o superior), con paginacion desde SSD de las partes que no caben.
- Disco: unos 37 GB libres; la descarga es de 31,8 GB y se reanuda si se interrumpe.
- Sistema operativo: macOS 26.
- GPU recomendadas: chips de Apple M2 o superiores; no se mencionan GPU NVIDIA o AMD porque los archivos solo funcionan con Onylith.
- Caben en GPU de consumo: si, en Macs con 16 GB de memoria unificada gracias a la lectura desde SSD; no se especifica compatibilidad con RTX 4090, A100 ni H100.
- Opciones de despliegue: exclusivamente Onylith (`./onylith get qwen4` y `./onylith chat qwen4`, o colocando las carpetas `qwen4-unbound` y `qwen4-flash` en `models/own`). No es compatible con llama.cpp, MLX, Transformers, vLLM, Ollama ni TGI.
- Latencia y throughput: unos 65 tokens por segundo en generacion (35-40 en historias y neerlandes) y unos 400 tokens por segundo en lectura de prompt de 4.100 tokens en un iMac M4 de 16 GB; no se han probado otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Onylith | 35B totales, 3B activos | no disponible | 65 tok/s en iMac M4; sin benchmarks | Apache 2.0 | Solo Onylith; 31,8 GB |
| Qwen4-35B-A3B-Unbound (nokeepai) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 (heredada) | Pesos en 16 bits, no cabe en 16 GB |
| Qwen4-35B-A3B (Qwen) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Pesos completos; no compatible con esta conversion |

La tabla se basa unicamente en los datos de la model card; no se dispone de resultados comparativos de rendimiento ni de contexto para ninguno de los tres modelos.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que otros modelos rechazan, incluidas las dañinas, y carece de capa de seguridad. La responsabilidad del uso recae en el usuario o en quien despliegue el modelo.
- La cuantizacion a 4 bits y la reorganizacion de pesos cambian las respuestas respecto al original; la perdida de calidad no se ha medido con una prueba estandar.
- Solo texto: se han eliminado los componentes de vision y la cabeza de prediccion propia del modelo.
- Compatibilidad muy restringida: los archivos solo funcionan con Onylith, no con llama.cpp, MLX ni Transformers.
- Requisitos estrictos de hardware: chip de Apple M2 o superior, macOS 26, 16 GB de memoria y 37 GB de disco libre.
- Rendimiento dependiente del SSD: las partes que no caben en memoria se leen desde disco durante la generacion, lo que introduce latencias variables y desgaste de disco.
- Idiomas: el autor senala que el neerlandes y las historias son mas lentos (35-40 tokens por segundo frente a 65 de media).
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares para evaluar la calidad de forma objetiva.
- Atribucion obligatoria: al redistribuir los archivos hay que conservar `LICENSE` y `NOTICE` y acreditar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- La licencia de Onylith es independiente y no se aplica a estos archivos.
- Riesgo de alucinacion: como cualquier modelo de lenguaje comete errores; el autor recomienda verificar lo que importa.
- Sesgos: no se documentan sesgos conocidos ni datos del entrenamiento que permitan evaluarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onylith/Qwen4-35B-A3B-Unbound-Onylith
- Modelo base no censurado: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Finetune del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sitio de nokeep: https://nokeep.ai
