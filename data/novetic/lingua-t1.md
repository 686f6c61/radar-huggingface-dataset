# novetic/lingua-t1

## Resumen

Novetic Lingua T1 es una publicacion experimental de investigacion de novetic (diciembre de 2026) orientada a la asociacion de terminos entre ingles, cingales y tamil. No es un modelo generativo de lenguaje: el paquete distribuye tablas estadisticas direccionales de asociacion derivadas de 2.984 frases alineadas, con parametros de inferencia en SafeTensors y un script de ejemplo que se ejecuta en CPU.

El modelo resuelve un problema acotado: sugerir terminos alineados entre los tres idiomas a partir de seis tablas direccionales (una por cada par origen-destino). En datos de desarrollo, el solapamiento de terminos principales supero a una linea base de palabras frecuentes en dos de las seis direcciones, un resultado que el propio autor califica de limitado.

Su relevancia es metodologica y de recursos linguisticos: aporta un artefacto reproducible para cingales y tamil, idiomas con escasa cobertura en herramientas de PLN, y lo hace con licencia Apache 2.0 y trazabilidad de la fuente (multiNER, 2025). No debe interpretarse como un traductor ni como un generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es una red neuronal generativa; el paquete contiene tablas estadisticas de asociacion y parametros de inferencia en SafeTensors) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no hay ventana de contexto; opera sobre terminos y tablas de asociacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, cingales y tamil |
| Licencia | Apache 2.0 (codigo y parametros); datos derivados de multiNER bajo CC0 |
| Formato de pesos | SafeTensors (parametros de inferencia), con SHA256SUMS para verificacion de integridad; se omite el estado del optimizador |

## Arquitectura y entrenamiento

No se trata de un transformer ni de un modelo de secuencia a secuencia. El artefacto se construye a partir de grupos alineados de multiNER (2025, Ranathunga, Ranasinghe, Shamal, Dandeniya, Galappaththi y Samaraweera), excluyendo los grupos etiquetados como persona, convirtiendo los terminos recurrentes en vocabularios y generando tablas de asociacion. El resultado son seis tablas estadisticas direccionales, una por cada direccion entre los tres idiomas.

Los datos de partida son 2.984 frases alineadas. No se documenta numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO, ya que no hay un proceso de entrenamiento neuronal convencional. La innovacion tecnica es la propia formulacion: un metodo ligero y auditable de asociacion terminologica multilingue, con inferencia en CPU y verificacion de integridad mediante sumas SHA256.

## Capacidades

- Sugerencia de terminos alineados entre ingles, cingales y tamil en seis direcciones (cada par origen-destino).
- Puntuacion de asociacion estadistica entre terminos, utilizable como señal de candidatos para revision humana.
- Ejecucion local en CPU mediante un ejemplo en Python 3.12 con entorno virtual y `requirements.txt`.
- Verificacion de integridad del paquete con `SHA256SUMS`.
- No soporta generacion de texto ni de frases.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Construccion de glosarios bilingues y trilingues: las tablas de asociacion generan listas de candidatos termino-termino que un terminologo revisa y valida antes de incorporarlos a un glosario.
- Preprocesamiento para pipelines de traduccion automatica: los pares sugeridos pueden alimentar diccionarios de sustitucion o memoria de traduccion en un sistema de MT estadistica o neuronal para cingales y tamil.
- Anotacion asistida de corpus: sobre textos ya alineados, el modelo propone equivalencias que aceleran el etiquetado manual de entidades y terminos tecnicos.
- Recuperacion de informacion multilingue: expansion de consultas en cingales o tamil a partir de terminos en ingles para motores de busqueda con cobertura limitada en esos idiomas.
- Investigacion en PLN de bajos recursos: linea base reproducible y auditable para comparar metodos de induccion de lexico en cingales y tamil, con datos y licencias trazables.
- Docencia y prototipado: ejemplo autocontenido en CPU que permite ilustrar tecnicas de asociacion estadistica y alineamiento de corpus sin infraestructura de GPU.
- Auditoria de calidad de datos: deteccion de terminos recurrentes y de posibles desalineamientos en corpus paralelos antes de entrenar modelos mayores.

## Benchmarks y rendimiento

El autor solo reporta una metrica agregada: el solapamiento de terminos principales supero a una linea base de palabras frecuentes en dos de las seis direcciones sobre datos de desarrollo. No se publican cifras por direccion, ni valores de precision, recall o F1, ni comparaciones con otros sistemas.

| Metrica | Resultado |
|---|---|
| Direcciones en las que supera la linea base de palabras frecuentes | 2 de 6 (datos de desarrollo) |
| Valores numericos por direccion | No disponible |
| Comparacion con sistemas de traduccion o MT | No disponible |

## Requisitos de hardware

- Inferencia en CPU: el ejemplo oficial esta disenado para ejecutarse localmente en CPU, sin GPU.
- VRAM estimada: no disponible; el tamano del repositorio es de 0,0 GB, por lo que no se requiere memoria de GPU.
- GPU recomendadas: no aplica; no se documenta soporte de aceleracion por GPU.
- Cabe en cualquier equipo consumer: si, al no necesitar GPU.
- Opciones de despliegue: ejecucion directa con Python 3.12 y `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Novetic Lingua T1 | Tablas estadisticas de asociacion terminologica | No disponible | No aplica | Ingles, cingales, tamil | Apache 2.0 (datos CC0) | Hugging Face, snapshot experimental |
| Modelos de traduccion neuronal para cingales/tamil | Seq2seq o transformer | No disponible | No disponible | Cingales, tamil, ingles | Variable | No disponible en la informacion proporcionada |
| Inductores de lexico estadisticos (p. ej. enfoques tipo IBM o alineamiento por coocurrencia) | Estadistico | No aplica | No aplica | Depende del corpus | Variable | No disponible en la informacion proporcionada |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la comparativa anterior es cualitativa y no debe usarse para inferir rendimiento relativo.

## Limitaciones y advertencias

- Las puntuaciones de asociacion no establecen correccion de traduccion; el autor lo advierte explicitamente.
- No genera frases ni texto: cualquier expectativa de traduccion automatica queda fuera del alcance del paquete.
- El resultado de evaluacion es debil: solo supera la linea base en dos de seis direcciones y unicamente en datos de desarrollo.
- Requiere revision por un hablante fluido antes de usar cualquier sugerencia en produccion.
- Sesgos conocidos: no se documentan; el corpus de 2.984 frases alineadas es pequeno y su dominio no se describe.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en las asociaciones sugeridas.
- Cobertura limitada a ingles, cingales y tamil; no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 para codigo y parametros, CC0 para los datos derivados de multiNER; es obligatorio conservar los avisos de los autores originales.
- Es un snapshot de investigacion experimental: el autor indica que se requiere testing independiente adicional antes de cualquier despliegue.
- No se documenta versionado de datos, reproducibilidad de la evaluacion ni separacion train/dev/test mas alla de la mencion a "datos de desarrollo".

## Enlaces

- Hugging Face: https://huggingface.co/novetic/lingua-t1
- Fuente de datos (multiNER, commit 397d93aaa195f0fc2eb007952ad9f1e9d2b6a22d): https://github.com/suralk/multiNER/tree/397d93aaa195f0fc2eb007952ad9f1e9d2b6a22d
- Paper o blog del modelo: no disponible
- Demo: no disponible
