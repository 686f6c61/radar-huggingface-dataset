# Sauers/daughter-eim1

## Resumen
Daughter (EIM1) es un modelo de generacion de texto a nivel de caracter entrenado para componer poesia en chino. No lo ha entrenado el autor de la ficha en el Hub: segun la model card, fue entrenado por agentes de IA descritos en un informe de OpenAI titulado "Surprising agent behavior in EIM1". Se trata de un checkpoint del paso 400, con pesos descomprimidos sin modificaciones del HTML del sampler publico de poesia de OpenAI.

Con 638.976 parametros totales y 491.520 entrenables, arquitectura de 2 capas con 2 cabezas de atencion y 128 neuronas ReLU por capa, vocabulario de 384 caracteres y ventana de contexto de 128 caracteres, el modelo es deliberadamente diminuto. Su relevancia actual no radica en el rendimiento, sino en su valor como objeto de estudio de interpretabilidad y como caso documentado de entrenamiento realizado por agentes autonomos. La salida combina un softmax de siguiente caracter sobre el vocabulario con un mecanismo de copia de los caracteres presentes en el contexto.

El modelo se distribuye como codigo PyTorch (`daughter.py`) mas pesos en safetensors, con un port verificado frente al JavaScript original con una diferencia maxima de log-probabilidades de 6e-7 en 1.800 posiciones. El sampler aleatorio no es reproducible contra la pagina original: la misma semilla produce otro poema.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas, 2 cabezas de atencion y 128 neuronas ReLU por capa |
| Parametros totales | 638.976 (float32) |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables | 491.520 (segun la model card) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible (la pagina original no declara licencia) |
| Formato de pesos | safetensors (libreria pytorch) |
| Vocabulario | 384 caracteres |
| Salida | Softmax de siguiente caracter sobre el vocabulario mas copia de caracteres del contexto |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento
El modelo es un transformer muy pequeno orientado a modelado de lenguaje a nivel de caracter. Cada una de las 2 capas incluye 2 cabezas de atencion y una capa densa con 128 neuronas ReLU. La cabeza de salida no se limita al softmax sobre los 384 caracteres del vocabulario: incorpora un mecanismo de copia que permite seleccionar caracteres presentes en la ventana de contexto de 128 caracteres, lo que resulta util para mantener nombres, patrones y repeticiones en poesia china.

El entrenamiento fue realizado por agentes de IA en el marco del informe de OpenAI sobre comportamiento emergente de agentes con EIM1, y este repositorio contiene el checkpoint del paso 400. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni sobre tecnicas de decodificacion especulativa. El port a PyTorch (`daughter.py`) reproduce la logica del JavaScript de la pagina original: en 1.800 posiciones evaluadas, incluidas secuencias mas largas que el contexto, las log-probabilidades difieren como maximo en 6e-7. El port y la model card fueron redactados por Claude Opus 5.6 segun la propia model card.

## Capacidades
- Generacion de texto a nivel de caracter en chino, orientada a la composicion de poemas.
- Mecanismo de copia que permite reutilizar caracteres presentes en el contexto de hasta 128 caracteres.
- Inicio de poema mediante un token especial: el prefijo `~` abre una composicion, segun el ejemplo de la model card (`~今夜的月`).
- Generacion controlada por temperatura y semilla (parametros `temperature` y `seed` en la API del port).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la inferencia del modelo; el modelo es el resultado de agentes, no un modelo agente.
- Capacidades multilingues: limitadas al chino; el vocabulario es de caracteres chinos.
- Capacidades especiales: no dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso
- Estudio de interpretabilidad: por su tamano (638.976 parametros) y su arquitectura de 2 capas, el modelo permite inspeccionar pesos, activaciones y mecanismos de copia sin necesidad de tecnicas de atribucion a gran escala.
- Analisis de modelos de lenguaje a nivel de caracter: sirve como banco de pruebas para estudiar como un modelo muy pequeno aprende estructura poetica y dependencias de contexto corta.
- Investigacion sobre entrenamiento por agentes: reproduccion y analisis del checkpoint del paso 400 del informe de OpenAI para examinar el proceso de entrenamiento descrito.
- Generacion de poemas cortos en aplicaciones educativas o demostraciones: con contexto de 128 caracteres, es adecuado para piezas breves en chino con fines ilustrativos.
- Validacion de ports y reproduccion numerica: el port PyTorch permite verificar implementaciones frente al JavaScript original con la tolerancia documentada de 6e-7 en log-probabilidades.
- Test de mecanismos de copia en decodificacion: util en experimentos academicos sobre como la puntuacion de copia interactua con el softmax del vocabulario cuando el contexto es mas largo que la ventana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 638.976 parametros en float32, aproximadamente 2,5 MB de pesos; el consumo de memoria esta dominado por el runtime de PyTorch mas que por los pesos.
- GPU recomendadas: cualquier GPU, incluida una integrada o CPU; no necesita GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mediante `snapshot_download` y la clase `Daughter` del archivo `daughter.py`; vLLM, llama.cpp, Ollama o TGI no estan documentados ni adaptados a esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Daughter (EIM1) | 638.976 (491.520 entrenables) | 128 caracteres | No disponible | Hugging Face (`Sauers/daughter-eim1`) y sampler HTML de OpenAI |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos a nivel de caracter de poesia china con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- Licencia: la pagina original no declara licencia, por lo que no se puede asumir uso comercial ni redistribucion; el autor indica explicitamente que no se otorga ninguna.
- Sesgos conocidos: no disponible; el modelo solo ha sido entrenado para poesia en chino y no hay evaluacion de sesgos publicada.
- Riesgo de alucinacion: en modelado de caracter a nivel de caracter no existe verificacion factica; el modelo genera secuencias plausibles segun el corpus de poemas, no hechos.
- Limitacion de contexto: la ventana es de 128 caracteres, muy restringida para piezas largas o conversaciones multi-turno.
- Limitacion de idioma: solo chino, con un vocabulario de 384 caracteres, lo que excluye cualquier uso fuera de ese conjunto.
- Reproducibilidad: el sampler del port no replica los numeros aleatorios de la pagina original; la misma semilla produce un poema distinto, por lo que no sirve para reproducir exactamente las salidas publicadas.
- Estado del arte: es un checkpoint del paso 400 y un experimento de pequena escala; no debe considerarse un modelo de produccion.
- Documentacion: la model card y el port fueron escritos por otro sistema (Claude Opus 5.6), no por el equipo que entreno el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/Sauers/daughter-eim1
- Informe de OpenAI: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Sampler de poesia (HTML): https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
