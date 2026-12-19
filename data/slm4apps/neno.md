# slm4apps/Neno

## Resumen

Neno (`slm4apps/Neno`) es un modelo de lenguaje extremadamente pequeno, de 504.704 parametros, disenado como compilador neuronal: recibe lineas de codigo fuente escritas en ingles natural (un lenguaje llamado Neno) y devuelve directamente el codigo maquina correspondiente a cada linea. Lo desarrolla el proyecto `slm4apps` y se distribuye bajo licencia Apache-2.0 en dos formatos: `neno.nmw` (formato propio del proyecto) y `neno.gguf` (compatible con llama.cpp).

El modelo tiene una arquitectura decoder-only de 64 dimensiones, 10 capas y 4 cabezas de atencion, con un vocabulario de 265 tokens formado por los 256 valores de byte y 9 marcadores, y una longitud de contexto de 16.384 tokens. Su relevancia radica en que demuestra que un modelo de medio millon de parametros entrenado desde cero, sin modelo base ni datos de terceros, puede actuar como backend de compilacion para generar binarios nativos en arm64 y x86-64 sin runtime de C ni compilador de C en el proceso de build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 64 dimensiones, 10 capas, 4 cabezas de atencion |
| Parametros totales | 504.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible (se distribuye en `.nmw` y `.gguf`; el GGUF se ha probado con KV cache f32 en CPU) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `neno.nmw` (formato propio, numeros planos con cabecera) y `neno.gguf` (arquitectura `llama` para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas, 64 dimensiones de modelo y 4 cabezas de atencion, con un vocabulario de 265 tokens: los 256 valores de byte (ids 0-255) y 9 marcadores (ids 256-264), donde el token 264 marca el fin de la generacion. No utiliza tokenizador de texto: opera directamente sobre ids de token, y es el comando `neno` el que construye los ids de entrada de cada linea. El contexto maximo es de 16.384 tokens.

El entrenamiento se realizo desde cero, sin modelo base y sin texto ni codigo de terceros: los datos se generaron con una semilla fija mediante un unico programa. El dataset cubre bloques de rutas, sentencias de tablas y bases de datos, respuestas JSON, reglas previas a cada peticion y manejadores de errores, asi como bucles, valores, frases y lineas de plugins del lenguaje, tanto con palabras inventadas como con palabras reales en ingles. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Traduccion de lineas de codigo fuente en ingles natural a unidades de codigo maquina (arm64 y x86-64) para cada linea.
- Generacion de rutinas auxiliares (servidor, JSON, almacenamiento y login) que el propio modelo escribe bajo las lineas fuente.
- Generacion de codigo para un lenguaje de programacion propio (Neno) orientado a servidores backend y bases de datos.
- Salida en binario nativo sin runtime de C ni compilador de C en el proceso de build.
- Soporte de nombres simbolicos para cadenas de texto: el modelo escribe nombres, no los caracteres literales.
- Capacidad de verificacion: cada unidad generada debe leerse como grupos completos, coincidir con los nombres que consumen sus grupos y no hacer pop de una pila vacia; un fallo detiene el build.
- Modo de inferencia directo con llama.cpp usando ids de token sin tokenizador de texto.
- No se documentan capacidades de razonamiento general, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Compilacion de servidores backend desde especificaciones en ingles: el modelo traduce cada linea de la descripcion (rutas, tablas, respuestas JSON) a codigo maquina, generando un programa nativo ejecutable sin depender de un compilador de C.
- Generacion de APIs REST: las lineas `when someone GETs /api/todos` o `when someone POSTs /api/todos` se traducen a rutinas de servidor y manejo de cuerpo de peticion, lo que permite prototipar endpoints con una sintaxis declarativa.
- Definicion de esquemas de base de datos: sentencias como `there is a table todos with title, done as true or false defaulting to false` se convierten en codigo de almacenamiento y validacion, util para generar capas de persistencia simples.
- Modo educativo sobre compiladores: al mostrar con `neno build --show` los bytes que el modelo escribe para cada linea, sirve como herramienta didactica para ensenar traduccion de lenguajes y generacion de codigo maquina.
- Integracion en pipelines de build automatizados: el comando `neno build app.neno` produce el binario de forma reproducible y con verificacion de cada unidad, adecuado para entornos de integracion continua.
- Evaluacion de modelos diminutos en investigacion: con 504.704 parametros y entrenamiento desde cero sobre datos sinteticos, es un banco de pruebas para estudiar compilacion neuronal y generacion de codigo maquina en modelos de baja capacidad.
- Despliegue embebido y de bajo consumo: el modelo ocupa 2 MB, lo que permite incluirlo en entornos con restricciones fuertes de memoria o en dispositivos Linux arm64 y x86-64.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Release gate | 1.800 / 1.800 exactas | Pruebas de aceptacion del proyecto |
| Velocidad | ~1.750 peticiones por segundo | Inferencia del modelo |
| Equivalencia GGUF vs motor nativo | 28 / 28 lineas token-equal | KV cache f32 en CPU con llama.cpp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 2 MB (2.018.843 bytes en `.nmw` y 2.031.072 bytes en `.gguf`), por lo que cabe en practicamente cualquier GPU y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo RTX 4090) o incluso CPU es suficiente.
- Cabe en consumer GPU: si, en cualquier GPU con al menos unos pocos MB de memoria libre.
- Opciones de despliegue: motor nativo del comando `neno` (formato `.nmw`) y llama.cpp (formato `.gguf`, arquitectura `llama`, con `n_ctx = 16384`).
- Latencia y throughput estimados: ~1.750 peticiones por segundo segun la model card; no se detalla la latencia por peticion ni el hardware de medida.
- Requisitos del instalador: Linux arm64 y x86-64, con `curl` (o `wget`) y `tar`; descarga el modelo y verifica su sha256.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada: Neno es un compilador neuronal de 504.704 parametros con vocabulario de bytes y entrenamiento desde cero sobre datos sinteticos, una categoria sin alternativas documentadas en la ficha.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neno (`slm4apps/Neno`) | 504.704 | 16.384 | Traduccion de ingles a codigo maquina | Apache-2.0 | Hugging Face (`.nmw`, `.gguf`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento usa datos sinteticos generados con semilla fija, por lo que el modelo solo conoce el dominio del lenguaje Neno y sus construcciones.
- Riesgo de alucinacion: el modelo genera bytes de codigo maquina; aunque el proceso de build verifica que cada unidad se lea como grupos completos, que los nombres coincidan y que no haya pop de pila vacia, no se documenta una garantia de correccion funcional mas alla de las 1.800 pruebas del release gate.
- Limitaciones de contexto o idioma: solo ingles; contexto maximo de 16.384 tokens; vocabulario de 265 tokens sin tokenizador de texto, por lo que no es utilizable como modelo de chat o generacion de texto general.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios).
- Caveats para produccion: el modelo depende del comando `neno` para construir los ids de entrada; con llama.cpp hay que proporcionar los ids directamente y detener la generacion en el token 264. El proyecto esta en version 0.2.0 y el modelo tiene 30 descargas y 0 likes en el Hub, lo que indica un ecosistema muy incipiente. La cuantizacion no esta documentada y la equivalencia con el motor nativo solo se ha probado con KV cache f32 en CPU.
- El formato `.nmw` es propio del proyecto y no es un formato estandar de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/slm4apps/Neno
- Repositorio GitHub del compilador Neno: https://github.com/slm4apps/neno
- Script de instalacion: https://raw.githubusercontent.com/slm4apps/neno/main/install.sh
- Banner del proyecto: https://raw.githubusercontent.com/slm4apps/neno/main/docs/img/banner.svg
- Diagrama de funcionamiento: https://raw.githubusercontent.com/slm4apps/neno/main/docs/img/how-it-works.svg
- Diagrama de build: https://raw.githubusercontent.com/slm4apps/neno/main/docs/img/build.svg
