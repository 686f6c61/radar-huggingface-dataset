# snmedia153/korean-web-page-inspector

## Resumen

Korean Web Page Inspector es un clasificador de páginas web coreanas publicado por el usuario snmedia153 en Hugging Face. No es un modelo generativo ni un transformer entrenado de extremo a extremo: combina un encoder multilingüe MiniLM congelado (paraphrase-multilingual-MiniLM-L12-v2, 384 dimensiones) con una cabeza ridge entrenada y un conjunto de reglas sobre la estructura del DOM. Su salida es un JSON que indica el tipo de página (13 categorías), el rol de los elementos de login y registro (20 roles) y su posición única en el HTML.

El problema que aborda es la ambigüedad de etiquetar una sola vez una página que mezcla contenido normal con formularios de acceso: el modelo separa el estado de la página (por ejemplo, `NORMAL`) de la presencia de elementos (`LOGIN_ENTRY`, `SIGNUP_ENTRY`), de modo que varias formas de login pueden coexistir y conservar su posición y relación. Está pensado para ejecutarse solo en CPU, con un contenedor Docker que funciona con 1,5 GB de memoria.

La relevancia es acotada pero concreta: automatiza la inspección de sitios coreanos (incluidos dominios en hangul y pantallas de apuestas) para pipelines de scraping, monitorización o análisis de fraude, devolviendo datos estructurados en lugar de texto libre. El repositorio no contiene pesos en el momento de la consulta (0,0 GB) y la librería declarada es `custom`, por lo que su uso requiere el código del proyecto, no una carga estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MiniLM congelado + cabeza ridge + reglas de estructura DOM + validación de selectores |
| Parametros totales | No disponible (el encoder base no se reentrena; solo se entrena la cabeza de clasificación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada al encoder; cadena de características limitada a 2.000 caracteres |
| Tipos de cuantizacion | No disponible (se distribuye como ONNX según las etiquetas) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (según etiquetas; el repositorio figura con 0,0 GB, pesos no verificables) |

## Arquitectura y entrenamiento

El sistema tiene cuatro componentes: un encoder multilingüe MiniLM congelado que convierte texto y atributos del DOM en embeddings de 384 dimensiones (media de tokens con máscara y normalización L2); una cabeza ridge con balanceo de clases que predice el estado de página, el rol de los elementos y su presencia; reglas estructurales del DOM que incorporan relaciones entre formularios y contenedores; y una validación de selectores que comprueba que la posición localizada es única en el HTML actual. La entrada de la cabeza de página combina el embedding de 384 dimensiones con 22 características estructurales (`structure-v1`). Los hiperparámetros declarados son coeficiente ridge de 0,1, umbral de similitud de embeddings de 0,45 y diferencia mínima entre las dos mejores puntuaciones de 0,10.

El entrenamiento se realizó sobre 1.374 registros aprobados (1.123 de entrenamiento y 251 de evaluación) en la versión `1790520990526655933`, con un modelo separado de 2.097 registros que incluye etiquetado automático. De las 1.374 páginas, 355 fueron etiquetadas por un asistente de IA (Claude) a partir de capturas y DOM guardado, y 1.019 fueron revisadas por personas. No hay RLHF ni DPO: el ajuste es supervisado sobre la cabeza. La evaluación se fija por dominio y plantilla para evitar fugas, y un nuevo modelo solo se aprueba si no empeora respecto al anterior en ese conjunto fijo. La versión actual añade tipos de página determinados por reglas (`BETTING`, `MEDIA_VIEWER`, `ACTION_RESULT`) que la cabeza no ha aprendido.

## Capacidades

- Clasificación de páginas web coreanas en 13 tipos (contenido normal, login, registro, error, apuestas, visor de medios, resultado de acción, entre otros).
- Detección de 20 roles de elementos, incluidos `LOGIN_ENTRY`, `SIGNUP_ENTRY`, `SIGNUP_NICKNAME`, `SIGNUP_BANK`, `SIGNUP_ACCOUNT`, `SIGNUP_HOLDER` y `SIGNUP_REFERRAL`.
- Localización de elementos con validación de unicidad del selector en el HTML (99,45 % de coincidencia única sobre 906 elementos).
- Distinción entre entradas visibles y ocultas: combina el indicador `shown` del índice con una medida de tamaño de caja (`onscreen`) para descartar formularios dentro de popups cerrados con `display:none`.
- Extracción de enlaces de contacto (`contact_links`) desde el atributo `href` para Telegram, Kakao y Line.
- Detección de pantallas de error del navegador y de pasarelas intermedias como `ERROR`.
- Procesamiento de dominios en hangul (por ejemplo, 야옹이.com) como parte de la evidencia de decisión.
- Entrada opcional de URL en `/api/predict` para usar la ruta como señal (por ejemplo, `/login`, `/sports`, `/match/...`).
- No soporta tool calling, agentes, visión ni modo de razonamiento; no es un modelo generativo.

## Casos de uso

- Monitorización de disponibilidad y estado de sitios coreanos: el clasificador devuelve el tipo de página y detecta pantallas de error del navegador o de pasarela, lo que permite alertar cuando un sitio deja de servir contenido normal.
- Detección de formularios de acceso en scrapers: al separar `LOGIN_ENTRY` de `SIGNUP_ENTRY` y validar la unicidad del selector, un pipeline puede decidir si necesita autenticarse antes de extraer datos y localizar el campo correcto sin heurísticas frágiles.
- Análisis de registro en portales de apuestas: los roles `SIGNUP_BANK`, `SIGNUP_ACCOUNT` y `SIGNUP_HOLDER` permiten inventariar qué datos financieros solicita cada sitio, útil para estudios de cumplimiento o de fraude.
- Auditoría de formularios de alta: la distinción entre campos de identidad y de verificación evita confundir un campo de confirmación de contraseña con el de acceso, lo que reduce errores en pruebas automatizadas de registro.
- Enriquecimiento de datasets de webs coreanas: la salida JSON con tipo de página, roles y posiciones se puede indexar en un almacén documental para clasificar corpus de scraping sin intervención manual.
- Extracción de canales de contacto: `contact_links` recupera direcciones de Telegram, Kakao o Line anunciadas en el sitio, aprovechable en tareas de atribución o de soporte.
- Clasificación de páginas de apuestas para filtrado de contenido: la regla `BETTING` distingue un panel de cuotas de la página de inicio del mismo sitio, lo que permite separar contenido general de secciones de apuestas en un crawler.

## Benchmarks y rendimiento

Los datos proceden de la evaluación interna del autor, no de un benchmark externo independiente. El propio autor advierte que la evaluación usa el mismo conjunto fijo y que el análisis de errores se empleó para ajustar reglas, por lo que no debe presentarse como benchmark externo.

| Metrica | Valor | Ambito |
|---|---:|---|
| Exactitud final de página | 98,39 % | 248 páginas de evaluación interna |
| Exactitud por sitio | 98,81 % | 112 sitios, contados una vez cada uno |
| Macro F1 de la cabeza de página | 0,6773 | 220 páginas, todas las clases |
| Macro F1 con reglas DOM | 0,9897 | misma evaluación interna |
| Coincidencia completa de rol de elemento | 92,27 % | 918 elementos revisados |
| Micro F1 de rol de elemento | 0,9545 | mismos elementos |
| Coincidencia única de posición | 99,45 % | 901 de 906 elementos |
| Validación cruzada de 5 pliegues (reglas actuales) | 95,69 % de exactitud; macro F1 0,9606 | 1.322 páginas aprobadas, agrupadas por sitio y plantilla |
| Validación cruzada de 5 pliegues (reglas anteriores) | 94,55 % de exactitud; macro F1 0,8418 | mismo conjunto |

## Requisitos de hardware

- Inferencia solo en CPU; el autor indica que el contenedor funciona con 1,5 GB de memoria (`--memory 1536m --cpus 2`).
- No requiere GPU; no se han publicado requisitos de VRAM porque el despliegue es CPU-only.
- El encoder base es MiniLM-L12 (12 capas, 384 dimensiones), de tamaño reducido, lo que explica el bajo consumo.
- Despliegue mediante Docker (`docker build -t page-inspector .`) o script `./start.ps1` en Windows; la interfaz web se sirve en el puerto 18791.
- API HTTP en `/api/predict` con campo opcional `url`.
- No se han publicado datos de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría es muy específica (clasificación de páginas web coreanas con roles de formulario y validación de selectores), y no se han encontrado alternativas con las que contrastar parámetros, contexto, rendimiento o licencia. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- El repositorio figura con 0,0 GB y no se han podido verificar los pesos; la disponibilidad real del artefacto ONNX no está confirmada.
- La librería es `custom`: no se carga con `transformers` ni con `sentence-transformers` de forma estándar; requiere el código del proyecto.
- El encoder está congelado; el modelo no aprende representaciones nuevas y su capacidad depende de MiniLM y de las reglas añadidas a mano.
- El alcance lingüístico es coreano e inglés; no hay evidencia de rendimiento en otras lenguas.
- La evaluación es interna y no independiente; el autor reconoce que el análisis de errores se usó para ajustar reglas, lo que puede inflar las métricas.
- La coincidencia de posición (99,45 %) no equivale a una tasa de clic exitoso en sitios reales.
- 355 de las 1.374 etiquetas fueron generadas por un asistente de IA, lo que introduce posible ruido en el entrenamiento.
- Los tipos `BETTING`, `MEDIA_VIEWER` y `ACTION_RESULT` se deciden por reglas y no por la cabeza, por lo que su cobertura depende de patrones de URL concretos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en la clasificación de formularios y en la detección de pantallas de error.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del encoder base (paraphrase-multilingual-MiniLM-L12-v2) y de los datos de entrenamiento, que incluyen capturas de sitios de apuestas.
- No apto para contenido fuera de la web coreana ni para tareas de generación, razonamiento o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snmedia153/korean-web-page-inspector
- Modelo en Kaggle: https://www.kaggle.com/models/yoonsai/korean-web-page-inspector
- Encoder base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Contacto del autor: mailto:snmedia153@gmail.com
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
