# slm4apps/Neno

## Resumen

Neno es un modelo de lenguaje diminuto de 504.704 parámetros desarrollado por slm4apps que funciona como compilador: traduce líneas de inglés plano (un lenguaje propio llamado Neno) a código máquina nativo. No es un modelo conversacional ni de propósito general, sino un componente especializado que escribe los bytes de instrucciones máquina para cada línea de código fuente, y el shell de Neno se encarga de nombrar cadenas, verificar, colocar y enlazar el resultado en un único binario nativo, sin runtime de C ni compilador de C en el proceso.

La arquitectura es un transformer decoder-only de 64 dimensiones, 10 capas y 4 cabezas de atención, con un vocabulario de solo 265 tokens (los 256 valores de byte más 9 marcadores) y una ventana de contexto de 16.384 tokens. Se distribuye en dos formatos: `neno.nmw` (formato propio del compilador, 2.018.843 bytes) y `Neno-505K-F32.gguf` (2.031.072 bytes) para llama.cpp. Está pensado para ejecutarse en CPU, en dispositivos edge (arm64 y x86-64), de forma offline y determinista, con una licencia Apache-2.0.

Su relevancia actual reside en que demuestra un caso extremo de especialización: un modelo de medio millón de parámetros que sustituye a un compilador tradicional para un lenguaje de dominio específico, con una puerta de calidad declarada por el autor (1.800 bloques exactos sobre 1.800) y una velocidad declarada de aproximadamente 1.750 peticiones por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 64 dimensiones, 10 capas, 4 cabezas de atencion |
| Parametros totales | 504.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | F32 (unico formato publicado: `Neno-505K-F32.gguf`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Neno-505K-F32.gguf`) y formato propio `neno.nmw` |
| Vocabulario | 265 tokens (256 valores de byte + 9 marcadores) |
| Version | 0.2.1 (tag `v0.2.1`) |
| Tamano en disco | ~2 MB por archivo |
| Pipeline declarado | translation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de dimensiones muy reducidas (64 dimensiones de modelo, 10 capas, 4 cabezas de atención) con un vocabulario de 265 tokens que cubre los 256 valores de byte posibles más 9 marcadores. Esta elección de vocabulario a nivel de byte es coherente con su tarea: emitir bytes de código máquina directamente, sin tokenización lingüística intermedia. El contexto es de 16.384 tokens, suficiente para procesar bloques de código fuente del lenguaje Neno.

El entrenamiento se realizó desde cero ("from-scratch", según las etiquetas del repositorio). No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El modo de funcionamiento descrito por el autor es determinista: el shell de Neno divide la fuente, asigna nombres cortos a las cadenas literales (de modo que el modelo escribe el nombre y nunca los caracteres), el modelo genera una unidad de código máquina por línea, y el shell verifica que cada unidad se lea como grupos completos, que los nombres coincidan con lo que esperan los grupos y que no se haga pop de una pila vacía; cualquier fallo detiene la compilación con un mensaje claro.

## Capacidades

- Traducción de inglés plano a bytes de código máquina para el lenguaje Neno (generación de código a bajo nivel).
- Generación de rutinas de soporte (servidor, JSON, almacenamiento, login) escritas como programas Neno del mismo modo que las líneas de usuario.
- Funcionamiento determinista y sin rechazos: las etiquetas del repositorio indican "no-refusals" y "always-answers".
- Ejecución en CPU, offline, en dispositivos edge (arm64 y x86-64), sin runtime de C ni compilador de C en el build.
- Compatibilidad con llama.cpp mediante el archivo GGUF.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingüe limitada al inglés (idioma declarado: en).

## Casos de uso

- Compilación de servidores HTTP en inglés: el modelo traduce declaraciones como "serve on port 8080" o "when someone GETs /api/todos" a código máquina nativo, permitiendo construir un servidor REST con base de datos a partir de texto en inglés sin escribir código de bajo nivel.
- Generación de backends para dispositivos edge: al ocupar ~2 MB y ejecutarse en CPU offline sobre arm64 y x86-64, encaja en entornos con recursos muy limitados donde no es viable desplegar un compilador completo ni un runtime pesado.
- Prototipado rápido de APIs REST: el ejemplo de la model card muestra una tabla `todos` con campos tipados y endpoints GET/POST generados a partir de descripciones en inglés, útil para validar ideas de API en minutos.
- Educación en compiladores y código máquina: al imprimir con `neno build hello.neno --show` los bytes que el modelo escribió para cada línea, sirve como herramienta didáctica para mostrar la correspondencia entre una línea de alto nivel y las instrucciones máquina generadas.
- Sistemas de build deterministas y auditables: la puerta de verificación del shell (comprobación de grupos, nombres y pila) convierte al modelo en un componente de compilación con errores detectables en tiempo de build en lugar de fallos silenciosos.
- Sustitución de un compilador tradicional en dominios acotados: para el lenguaje Neno, el modelo actúa como backend de compilación con una velocidad declarada de ~1.750 peticiones por segundo, adecuado para pipelines de generación de binarios en serie.
- Integración en flujos de CI/CD: la instalación mediante un script (`install.sh`) que descarga el modelo y verifica su sha256 facilita incorporar la generación de binarios Neno a pipelines automatizados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Traduccion ingles a bytes de programa | Neno release gate (1.800 bloques retenidos) | Bloques exactos (%) | 100 |
| Traduccion ingles a bytes de programa | Neno release gate (1.800 bloques retenidos) | Bloques incorrectos silenciosos | 0 |
| Traduccion ingles a bytes de programa | Neno example and test programs (27) | Compilados byte a byte como la referencia (%) | 96,3 |
| GGUF equivale al motor integrado | Neno GGUF check lines (28) | Lineas identicas en tokens (%) | 100 |

Velocidad declarada por el autor: aproximadamente 1.750 peticiones por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ocupa ~2 MB en disco en F32 y está diseñado para ejecutarse en CPU, por lo que la memoria necesaria es del orden de unos pocos megabytes.
- GPU recomendadas: no aplica; el modelo está orientado a CPU (etiquetas "cpu", "on-device", "edge").
- Cabe en cualquier GPU consumer y en CPU de escritorio, portátil o dispositivo embebido; no se especifican modelos concretos de GPU.
- Plataformas soportadas: macOS con Apple silicon, Linux arm64 y x86-64; en Windows, dentro de WSL.
- Opciones de despliegue: el comando `neno` (carga el modelo automáticamente) y llama.cpp mediante `Neno-505K-F32.gguf`.
- Latencia y throughput: ~1.750 peticiones por segundo declaradas por el autor; no se publican cifras de latencia por petición.
- Requisitos de instalación: `curl` (o `wget`) y `tar`; el instalador descarga el modelo y verifica su sha256.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (compiladores neuronales de dominio específico con vocabulario a nivel de byte y tamaño de medio millón de parámetros).

## Limitaciones y advertencias

- Dominio extremadamente restringido: el modelo solo traduce inglés del lenguaje Neno a código máquina; no es un modelo de propósito general y no debe usarse para conversación, código en otros lenguajes ni tareas fuera de su compilador.
- Idioma único: solo inglés (en); no hay soporte multilingüe.
- Resultados de benchmarks no verificados: todas las métricas de la model-index tienen `verified: false` y proceden del propio autor; el 96,3 % en los 27 programas de ejemplo indica que no todos los programas se compilan byte a byte igual que la referencia.
- Riesgo de alucinación en el sentido de generar bytes incorrectos: mitigado parcialmente por la verificación del shell de Neno (grupos, nombres y pila), que detiene el build ante un fallo, pero no garantiza corrección semántica del programa generado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats de producción: el modelo se declara determinista y sin rechazos ("always-answers"), lo que implica que siempre emitirá una respuesta aunque sea incorrecta; la seguridad depende de la puerta de verificación del shell. La instalación en Windows requiere WSL. El formato `neno.nmw` es propio y no un pickle, por lo que requiere el toolchain `neno` para su uso directo.
- Tamaño del repositorio: 0.0 GB según los metadatos del Hub, coherente con archivos de ~2 MB.

## Enlaces

- Hugging Face: https://huggingface.co/slm4apps/Neno
- Repositorio GitHub del compilador Neno: https://github.com/slm4apps/neno
- Documentación del método de seguridad y puerta de calidad: https://github.com/slm4apps/neno/blob/main/docs/safety.md
- Script de instalación: https://raw.githubusercontent.com/slm4apps/neno/main/install.sh
- Banner del proyecto: https://raw.githubusercontent.com/slm4apps/neno/main/docs/img/banner.svg
- Diagrama de funcionamiento: https://raw.githubusercontent.com/slm4apps/neno/main/docs/img/how-it-works.svg
- Diagrama de build: https://raw.githubusercontent.com/slm4apps/neno/main/docs/img/build.svg
