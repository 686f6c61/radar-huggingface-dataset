# SmallAICreator/HF-Hub-Pocket

## Resumen

HF Hub Pocket es una aplicacion nativa para Android, no un modelo de lenguaje, publicada en el repositorio de Hugging Face de SmallAICreator y desarrollada por UltraLabs. Su funcion es actuar como cliente no oficial del Hugging Face Hub desde el movil: permite explorar modelos, datasets y Spaces, leer model cards completas, buscar con filtros y descargar archivos GGUF directamente al telefono. El repositorio incluye un APK de aproximadamente 3 MB y no contiene pesos de ningun modelo, por lo que las etiquetas "gguf" y "huggingface-hub" describen la funcionalidad de la app, no su naturaleza.

La aplicacion esta escrita en Kotlin con Jetpack Compose y Material 3, requiere Android 10 o superior (minSdk 29, targetSdk 36) y funciona sin cuenta, aunque ofrece inicio de sesion opcional con Hugging Face para acceder a repositorios privados y gestionar repositorios propios. Su relevancia practica esta en facilitar el acceso movil al ecosistema de Hugging Face y la descarga de cuantizaciones GGUF para ejecucion local en el dispositivo, algo que hasta ahora requeria un navegador de escritorio o herramientas de linea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion Android nativa (Kotlin, Jetpack Compose, Material 3) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica a la app; la app muestra y descarga cuantizaciones GGUF de terceros (Q8_0, Q5_K_M, Q4_K_M, etc.) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; la app distribuye un APK (HFHubPocket-1.3.apk, ~3 MB) y descarga archivos GGUF de repositorios de terceros |

## Arquitectura y entrenamiento

No procede: este repositorio no contiene un modelo entrenado. Se trata de una aplicacion Android nativa escrita en Kotlin con Jetpack Compose y Material 3, empaquetada como APK (`com.ultralabs.hubpocket`) de aproximadamente 3 MB. No hay datos de entrenamiento, arquitectura de red neuronal, proceso de RLHF/DPO ni innovaciones de inferencia que describir.

Los detalles tecnicos relevantes de la aplicacion son: minSdk 29 (Android 10), targetSdk 36, uso del gestor de descargas nativo de Android (que permite descargas en segundo plano y reanudacion tras cortes), renderizado de model cards con tablas desplazables horizontalmente, y comunicacion restringida a `huggingface.co` y a los Spaces que el usuario abra. La version 1.3 anade inicio de sesion con Hugging Face mediante la pagina oficial de login, gestion de repositorios (privacidad, renombrado, borrado, creacion) y tablas desplazables en las model cards.

## Capacidades

- Exploracion del Hub: modelos, datasets y Spaces en tendencias, con actualizacion por gesto de tirar hacia abajo.
- Fila de modelos GGUF en tendencia que pueden ejecutarse localmente en el telefono.
- Busqueda en vivo con ordenacion por tendencia, likes, descargas, actualizacion reciente o novedad.
- Filtros: solo GGUF, y tareas como generacion de texto, image-text-to-text, text-to-image, reconocimiento de voz y text-to-speech.
- Historial de busquedas recientes y desplazamiento infinito.
- Paginas de repositorio con fichas de estadisticas y tarjeta de detalles (parametros, arquitectura, longitud de contexto, licencia, libreria, tamano e idiomas).
- Renderizado completo de model cards y dataset cards con codigo, imagenes y tablas; las tablas anchas se desplazan horizontalmente.
- Enlaces "Built on" para saltar al modelo base.
- Navegacion de carpetas y previsualizacion de archivos de configuracion y codigo.
- Selector de cuantizacion para repos GGUF: muestra cada cuantizacion como tarjeta ordenada por tamano y marca una eleccion "Best pick" segun el tamano del modelo (Q8_0 por debajo de 1,5B; Q5_K_M entre 1,5B y 4B; Q4_K_M por encima).
- Descargas mediante el gestor nativo de Android, con anillos de progreso, comprobacion de espacio libre y archivos guardados en `Download/HubPocket/<repo>`.
- Apertura de Spaces en pantalla completa dentro de la app, con carga de imagenes y audio.
- Biblioteca local de repositorios guardados y descargas (abrir, compartir, borrar).
- Cuenta opcional: inicio de sesion con Hugging Face o token, perfil, seguidores, organizaciones, likes, descarga de repos privados y modelos con acceso concedido, gestion de repositorios propios o de organizacion.
- Personalizacion visual: colores Material You, tema claro/oscuro/sistema, rail lateral en horizontal, enlaces `huggingface.co` que abren el repo directamente en la app.
- Privacidad: sin anuncios, sin analitica ni rastreadores; la sesion se almacena en el telefono y se borra al cerrar sesion.

## Casos de uso

- Descarga de GGUF para ejecucion local en el telefono: el usuario busca un modelo con filtro GGUF, elige la cuantizacion recomendada (por ejemplo Q4_K_M para modelos de mas de 4B) y la descarga en segundo plano con el gestor de Android; despues puede cargarla en una app de inferencia local compatible con GGUF.
- Consulta rapida de model cards desde el movil: investigadores que revisan parametros, longitud de contexto, licencia e idiomas de un modelo sin abrir el portatil, con tablas desplazables y renderizado de codigo e imagenes.
- Gestion de repositorios en desplazamiento: el autor de un modelo puede cambiar la visibilidad de un repo, renombrarlo, moverlo entre organizaciones o borrarlo desde el telefono tras iniciar sesion.
- Acceso a repositorios privados y modelos con gate: tras aceptar la licencia en la web, el usuario descarga los pesos desde la app con su cuenta autenticada.
- Ejecucion de demos de Spaces: abrir un Space de image-text-to-text o text-to-image en pantalla completa y subir imagenes o audio desde el dispositivo, util para probar demos sin escritorio.
- Seguimiento de tendencias del ecosistema: revisar que modelos, datasets y Spaces estan en tendencia y guardar repositorios en la biblioteca local para consultarlos sin conexion.
- Comparacion rapida de cuantizaciones: la vista de tarjetas ordenadas por tamano permite decidir que GGUF descargar segun el espacio libre del telefono, con comprobacion previa de espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K. El unico dato de rendimiento mencionado es el tamano del APK (aproximadamente 3 MB) y el requisito minimo de Android 10.

## Requisitos de hardware

- No requiere GPU: es una aplicacion Android que se ejecuta en telefono o tableta.
- Requisito minimo: Android 10 (API 29) o superior; targetSdk 36.
- Espacio en disco: aproximadamente 3 MB para el APK, mas el espacio de los archivos GGUF que se descarguen (la app comprueba el espacio libre antes de descargar archivos grandes).
- Memoria y almacenamiento adicionales dependen del tamano de los modelos GGUF descargados; la app no ejecuta inferencia por si misma, solo descarga.
- Despliegue: instalacion manual del APK (`HFHubPocket-1.3.apk`) permitiendo "instalar apps desconocidas" en el navegador o gestor de archivos; no se distribuye por Google Play segun la informacion disponible.
- Latencia y throughput: no disponibles (no aplica a una app cliente).

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion. Como referencia cualitativa, la app se posiciona frente al uso del sitio web de Hugging Face en el navegador movil y frente a herramientas de linea de comandos como `huggingface-cli`, pero no se dispone de datos de comparacion medidos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni imagenes; cualquier expectativa de inferencia es incorrecta.
- Cliente no oficial: la propia model card indica que no esta afiliado ni respaldado por Hugging Face.
- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide conocer las condiciones de uso, redistribucion o uso comercial del APK.
- Sin datos de idiomas soportados: la interfaz parece estar en ingles segun la model card, pero no se confirma.
- Dependencia de la API de Hugging Face: la app solo habla con `huggingface.co` y con los Spaces que se abren; cambios en la API o en el login pueden romper funcionalidades.
- Seguridad de instalacion: al distribuirse como APK fuera de Google Play, el usuario debe habilitar la instalacion de apps desconocidas y asumir el riesgo de verificar el origen del binario.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: no hay evidencia de adopcion ni de mantenimiento continuado.
- La ejecucion local de los GGUF descargados depende de aplicaciones de terceros compatibles con GGUF en Android; la app no incluye motor de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SmallAICreator/HF-Hub-Pocket
- Descarga directa del APK: https://huggingface.co/SmallAICreator/HF-Hub-Pocket/resolve/main/HFHubPocket-1.3.apk?download=true
- Perfil del autor: https://huggingface.co/SmallAICreator
- Hugging Face Hub: https://huggingface.co
