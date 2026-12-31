# PollikLabs/PollikAI-1.3-Flash-GGUF

## Resumen

PollikAI-1.3-Flash-GGUF es la distribucion en formato GGUF de PollikAI 1.3 Flash, un modelo de chat en ingles de caracter experimental desarrollado por PollikLabs. Cuenta con 97.536.768 parametros (aproximadamente 97,5 millones) y una ventana de contexto de 1.024 tokens, lo que lo situa en la categoria de modelos pequenos orientados a conversacion en CPU.

Su relevancia no reside en la escala, sino en el ejercico de implementacion: el modelo emplea una arquitectura no estandar (MLP GELU de doble proyeccion, RoPE de mitad partida y un pre-tokenizador propio) que requiere un build personalizado de llama.cpp, publicado con parche y runner de CPU para Windows x64. El repositorio GGUF incluye cinco cuantizaciones (F16 a Q4_K_M) y un fichero de verificacion que compara los tokens de mayor puntuacion frente al checkpoint FP32 original.

La licencia MIT y la disponibilidad de codigo fuente lo hacen util para experimentacion sobre arquitecturas alternativas y para pruebas de conversion de pesos, no para despliegues en produccion con requisitos de calidad o contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLP GELU de doble proyeccion, RoPE de mitad partida y pre-tokenizador propio (requiere build Pollik de llama.cpp) |
| Parametros totales | 97.536.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16, Q8_0 (por defecto), Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo base en safetensors/FP32, segun indica la model card) |

Tabla de ficheros publicada por el autor:

| Formato | Tamano (MB) | Coincidencias de token top entre 32 |
|---|---:|---:|
| F16 | 195,7 | 32 |
| Q8_0 (por defecto) | 104,3 | 32 |
| Q6_K | 80,6 | 31 |
| Q5_K_M | 71,7 | 29 |
| Q4_K_M | 63,3 | 29 |

## Arquitectura y entrenamiento

La model card describe una arquitectura de tipo transformer con dos desviaciones respecto al estandar de llama.cpp: un MLP GELU con dos proyecciones y una implementacion de RoPE con particion en mitades (split-half). El tokenizador tambien es personalizado, lo que implica que el vocabulario y las reglas de pre-tokenizacion no coinciden con los de los modelos convencionales.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni la longitud de entrenamiento en contexto. El unico dato de calidad publicado es el test de verificacion de la conversion, que compara el token de mayor puntuacion frente al checkpoint FP32 original en cuatro posiciones de ocho prompts cortos; el propio autor advierte que esta prueba no mide la calidad global de las respuestas. El runner de CPU incluido decodifica de forma voraz (sin muestreo) y genera hasta 128 tokens por respuesta.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat.
- Razonamiento basico y respuesta a preguntas factuales sencillas (el ejemplo de la model card es la capital de Polonia).
- Ejecucion en CPU x86-64 con extensiones AVX2, FMA y F16C mediante el runner propio.
- Interfaz interactiva por linea de comandos con comandos `/reset` y `/exit`, y modo de una sola pregunta por argumento.
- Compatibilidad de endpoints declarada en los metadatos del Hub (`endpoints_compatible`).
- Sin capacidades documentadas de tool calling, function calling, agentes, vision, audio, modo thinking ni multilingueismo: el modelo solo declara ingles.

## Casos de uso

- Pruebas de arquitecturas alternativas en llama.cpp: sirve para validar el parche `pollik.patch`, el build con CMake y el comportamiento de un MLP GELU de doble proyeccion frente al MLP estandar, sin depender de GPU.
- Pruebas de conversion y cuantizacion: el fichero `verification.json` permite comparar la fidelidad de F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M frente al checkpoint FP32 en prompts cortos, como banco de pruebas de pipelines de cuantizacion.
- Experimentacion docente o de aprendizaje sobre tokenizacion: al usar un pre-tokenizador propio, es un caso practico para estudiar el impacto del tokenizador en la salida de un modelo de ~97 M de parametros.
- Prototipado de interfaces de chat en Windows: el runner `pollik-gguf.exe` y `start.bat` permiten montar una demo de conversacion en CPU sin instalar Python ni dependencias adicionales.
- Evaluacion de latencia en CPU: con 63,3 MB en Q4_K_M y 104,3 MB en Q8_0, es adecuado para medir throughput de decodificacion voraz en equipos sin GPU y comparar frente a modelos del mismo orden de magnitud.
- Integracion en pipelines de texto muy corto: por su ventana de 1.024 tokens y su generacion limitada a 128 tokens, encaja en tareas de completado breve o clasificacion conversacional simple dentro de entornos controlados y no criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de calidad es el test de conversion descrito en la model card: coincidencia del token de mayor puntuacion frente al checkpoint FP32 en 4 posiciones de 8 prompts cortos, con 32/32, 32/32, 31/32, 29/32 y 29/32 para F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M respectivamente. El autor indica explicitamente que esta prueba no mide la calidad global de las respuestas.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el runner oficial es de CPU. En caso de cargarse en GPU, el peso en memoria rondaria los 0,2 GB en F16 y los 0,1 GB en Q8_0.
- CPU: se exige soporte de AVX2, FMA y F16C en Windows x64 para el runner incluido.
- GPU recomendadas: no disponibles. Cualquier GPU con suficiente memoria para 0,2 GB podria alojar los pesos, pero la compatibilidad con el backend estandar de llama.cpp no esta garantizada por la arquitectura personalizada.
- Cabe en GPU de consumo: si, en terminos de memoria (menos de 0,2 GB en F16); la limitacion real es la compatibilidad del kernel y del tokenizador, no el espacio.
- Opciones de despliegue: build Pollik de llama.cpp compilado con CMake 3.20+ y compilador C++17, usando el parche `pollik.patch` sobre el commit `0fd7adf8e96a15903f4d77e452b23c9eddfe1151` de `ggml-org/llama.cpp`; runner `pollik-gguf.exe` para Windows x64. La model card advierte que la compatibilidad con llama.cpp estandar, Ollama y LM Studio no esta garantizada.
- Latencia y throughput estimados: no disponibles; el runner decodifica de forma voraz y limita la respuesta a 128 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor con modelos de la misma categoria, por lo que no es posible ofrecer una comparativa cuantitativa fiable. Los unicos ejes verificables frente a alternativas de ~100 M de parametros para texto son el tamano, la ventana de contexto, la licencia y los requisitos de ejecucion:

| Aspecto | PollikAI-1.3-Flash-GGUF | Alternativas de ~100 M | Alternativas con contexto largo |
|---|---|---|---|
| Parametros | 97.536.768 | no disponible | no disponible |
| Contexto | 1.024 tokens | no disponible | no disponible |
| Idiomas | Ingles | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Formato | GGUF (5 cuantizaciones) | no disponible | no disponible |
| Ejecucion | Runner propio de CPU; no garantizado en llama.cpp, Ollama ni LM Studio | no disponible | no disponible |
| Benchmarks publicados | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede inventar hechos, repetirse y olvidar detalles de la conversacion.
- La ventana de contexto de 1.024 tokens es muy reducida: cualquier conversacion multi-turno supera ese limite en pocos intercambios.
- Solo soporta ingles; no hay datos de comportamiento en castellano ni en otros idiomas.
- Requiere un build modificado de llama.cpp con parche sobre un commit concreto. Fuera de esas condiciones, la compatibilidad con llama.cpp estandar, Ollama y LM Studio no esta garantizada, y el tokenizador personalizado impide asumir el comportamiento de herramientas de terceros.
- El runner oficial decodifica de forma voraz (sin temperatura, top-p ni muestreo) y limita la salida a 128 tokens, lo que restringe el tipo de respuestas obtenibles.
- El modelo es experimental y no se han publicado benchmarks que respalden su calidad; su uso en produccion no esta justificado por evidencia.
- El test de verificacion de cuantizaciones compara solo el token de mayor puntuacion en 32 posiciones, por lo que no es una medida de calidad y no detecta degradaciones mas sutiles.
- El repo se publica bajo MIT, pero incorpora codigo de llama.cpp y un aviso de WordNet con sus propios terminos (`LICENSE-llama.cpp.txt` y `WORDNET-LICENSE.txt`) que deben revisarse antes de redistribuir.
- El binario se distribuye para Windows x64 y el usuario debe revisar el codigo fuente o recompilarlo antes de ejecutarlo, segun recomienda el autor.

## Enlaces

- Modelo GGUF: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-GGUF
- Modelo base: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash
- Repositorio de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp
- Fichero de verificacion de cuantizaciones: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-GGUF/blob/main/verification.json
- Licencia MIT del repositorio: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-GGUF/blob/main/LICENSE
- Aviso de terceros (llama.cpp): https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-GGUF/blob/main/LICENSE-llama.cpp.txt
- Aviso de WordNet: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-GGUF/blob/main/WORDNET-LICENSE.txt
