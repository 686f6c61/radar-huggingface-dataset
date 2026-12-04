# zKermit/dense-q3-gate

## Resumen

dense-q3-gate es una cuantizacion GGUF derivada de IBM Granite 4.0 1B, un modelo de lenguaje denso de 1.630 millones de parametros publicado por IBM bajo licencia Apache 2.0. El autor del repositorio, zKermit, ha generado esta variante especifica para su despliegue en la placa Ultra96-V2, una plataforma FPGA con recursos de memoria muy limitados. El modelo base Granite 4.0 1B emplea una arquitectura transformer densa y esta orientado a tareas conversacionales, generacion de codigo y razonamiento ligero en entornos con restricciones de computo.

La particularidad de esta ficha es que no se trata de un modelo nuevo, sino de una re-cuantizacion con una estrategia mixta: los pesos de las matrices se han re-cuantizado a Q4_K, mientras que las proyecciones gate y up de las capas 2 a 37 utilizan Q3_K calibrado. Ademas, el autor ha fusionado tensores QKV (40 proyecciones) y gate/up (36 proyecciones) en tensores concatenados, lo que requiere un loader modificado de llama.cpp incluido con el acelerador. El archivo resultante ocupa 841.776.608 bytes (aproximadamente 0,8 GB), lo que lo hace viable en dispositivos con menos de 1 GB de RAM disponible para pesos.

Su relevancia es acotada pero clara: demuestra una tecnica de cuantizacion agresiva y fusion de tensores para llevar un modelo de 1.6B a hardware embebido tipo FPGA/SoC, manteniendo la compatibilidad con el ecosistema llama.cpp mediante un fork del loader. No obstante, al tener cero descargas y cero likes en el momento de la consulta, se trata de un artefacto experimental de un unico autor, no de una distribucion mantenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de IBM Granite 4.0 1B) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K para matrices de pesos; Q3_K calibrado para proyecciones gate y up en capas 2-37; tensor fusionado gate/up |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es IBM Granite 4.0 1B, un transformer denso de 1.630 millones de parametros. Esta ficha no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo base; esos datos deben consultarse en la model card original de ibm-granite/granite-4.0-1b. Lo que si documenta esta model card es el proceso de cuantizacion: se parte del GGUF Q8_0 oficial de IBM y se re-cuantizan las matrices a Q4_K, mientras que las proyecciones gate y up de las capas 2 a 37 se cuantizan a Q3_K con calibracion (probablemente mediante imatrix, segun el tag del repositorio).

La innovacion tecnica destacable es la fusion de tensores: el autor concatena las filas cuantizadas de 40 proyecciones QKV y 36 proyecciones gate/up en tensores unicos. Esta fusion reduce el numero de operaciones de carga y puede mejorar la localidad de memoria en el acelerador, pero rompe la compatibilidad con el loader estandar de llama.cpp, por lo que se requiere la version modificada que se distribuye con la placa Ultra96-V2. El archivo probado tiene SHA-256 18a161ab9095a51d7b4da2d89341486357813d8a7b569489044a9d0f45c4abc3, lo que permite verificar la integridad de la descarga.

## Capacidades

- Generacion de texto conversacional en un modelo de 1.6B, adecuado para respuestas cortas y tareas de instruccion simple.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano del modelo.
- Generacion de codigo y asistencia de programacion a pequena escala (el modelo base Granite esta orientado a codigo, aunque esta ficha no detalla el rendimiento especifico tras la cuantizacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; por tamano, no es un modelo disenado para planificacion compleja.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo base es solo texto.
- Inferencia en hardware embebido mediante llama.cpp modificado, lo que constituye su capacidad diferencial.

## Casos de uso

- Inferencia en placa Ultra96-V2: el caso de uso principal y documentado. El modelo cabe en 0,8 GB de pesos y se ejecuta con el loader modificado incluido con el acelerador, lo que permite desplegar un LLM conversacional en un SoC/FPGA con recursos limitados.
- Prototipado de asistentes embebidos: para demostraciones de interfaz de voz o texto en dispositivos de borde, el modelo puede generar respuestas conversacionales cortas sin depender de la nube, aunque con latencia y calidad limitadas por el hardware.
- Clasificacion y etiquetado de texto ligero: tareas de extraccion de entidades o categorizacion de mensajes en un pipeline local, aprovechando el bajo consumo del dispositivo.
- Generacion de codigo asistida en entornos sin conectividad: para autocompletar fragmentos pequenos o explicar funciones en un IDE offline, siempre que se acepte la perdida de calidad frente a modelos mayores.
- Educacion y experimentacion con cuantizacion: el repositorio sirve como referencia practica de re-cuantizacion mixta Q4_K/Q3_K y fusion de tensores para investigadores que quieran replicar la tecnica en otros modelos.
- Pruebas de regresion de llama.cpp modificado: util para validar que el fork del loader maneja correctamente tensores fusionados y cuantizaciones heterogeneas antes de desplegar en produccion embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,8 GB solo para los pesos (841.776.608 bytes); hay que anadir el espacio para el contexto KV y el runtime de llama.cpp, por lo que en la practica se necesitan al menos 1-1,5 GB de memoria disponible.
- GPU recomendadas: no aplica para el caso documentado; el modelo esta pensado para la Ultra96-V2 (FPGA/SoC). En GPU convencional podria ejecutarse en cualquier tarjeta con 2 GB o mas, pero no es el objetivo del autor.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con 2 GB o mas de VRAM, aunque el interes real es el despliegue embebido.
- Opciones de despliegue: llama.cpp con el loader modificado obligatorio para los tensores fusionados; no es compatible con el llama.cpp estandar ni, previsiblemente, con vLLM, TGI u Ollama sin adaptaciones.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del acelerador Ultra96-V2 y de la implementacion del loader.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zKermit/dense-q3-gate | 1,63B | no disponible | Q4_K / Q3_K mixta, tensores fusionados | Apache 2.0 | GGUF, loader modificado |
| ibm-granite/granite-4.0-1b (base) | 1,63B | no disponible | safetensors y GGUF Q8_0 oficial | Apache 2.0 | Hugging Face, ecosistema estandar |
| Modelos densos de ~1-2B (p. ej. variantes Llama o Qwen de ese rango) | 1-2B | variable | multiples | variable | amplia |

La comparativa directa mas relevante es con el modelo base de IBM: este repositorio sacrifica calidad de cuantizacion (Q3_K en parte de las capas) y compatibilidad con el loader estandar a cambio de un tamano reducido y una fusion de tensores optimizada para un acelerador concreto. Frente a otros modelos de 1-2B del ecosistema, la diferencia no esta en capacidad sino en el formato y el objetivo de despliegue embebido.

## Limitaciones y advertencias

- Cuantizacion agresiva: el uso de Q3_K en las proyecciones gate y up de las capas 2-37 degrada la calidad respecto al Q8_0 original; se espera mayor perplexity y mas errores en tareas de razonamiento.
- Compatibilidad rota: los tensores fusionados exigen el loader modificado de llama.cpp; el modelo no cargara en versiones estandar, lo que limita su portabilidad y su uso en herramientas como Ollama o vLLM.
- Modelo de 1,6B: capacidad limitada para razonamiento complejo, matematicas y contexto largo; riesgo elevado de alucinacion en dominios especializados.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; al derivar de Granite 4.0 1B, hereda los sesgos del modelo base, que no se detallan aqui.
- Idiomas: no se especifican los idiomas soportados; no debe asumirse un multilingue robusto.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene cero descargas y un unico mantenedor, por lo que la continuidad no esta asegurada.
- Verificacion de integridad: conviene comprobar el SHA-256 indicado antes de desplegar, dado que el archivo se distribuye fuera de los canales oficiales de IBM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zKermit/dense-q3-gate
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- GGUF Q8_0 de origen: https://huggingface.co/ibm-granite/granite-4.0-1b-GGUF/blob/638f3dd95f5183fadecdc7b57064b5f7eb6f8b87/granite-4.0-1b-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
