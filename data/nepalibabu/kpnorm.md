# nepalibabu/kpnorm

## Resumen

kpnorm es un normalizador ortografico y de espaciado entre palabras para nepalí (escritura devanagari), publicado por Anudeep Sharma bajo el identificador nepalibabu. No es un modelo neuronal: se trata de un motor basado en reglas, sin pesos, que aplica una norma ortografica publicada concreta, la *Kalebung Prastavana* (resoluciones de Kalimpong de 2016, ed. Sanjay Bista, Upma Prakashan, 2017). Su proposito es unificar variantes de grafia y de separacion de palabras en nepalí, un problema frecuente en corpus de baja recursos donde la ortografia no esta estandarizada.

La caracteristica diferencial es la trazabilidad: cada edicion aplicada se reporta junto con la regla que la motiva, la pagina del libro de referencia y los desplazamientos de caracteres sobre el texto original. Cuando las reglas no deciden, el texto se deja tal cual, lo que reduce el riesgo de sobrerregularizacion. El proyecto se distribuye como paquete Python (requiere Python 3.10 o superior y solo depende de PyYAML) y esta en estado beta.

Es relevante ahora porque ataca una capa previa del pipeline de PLN (normalizacion) que suele pasarse por alto en lenguas de bajos recursos, y lo hace con una licencia permisiva (Apache-2.0) y una API sencilla que permite integrarlo en tareas de limpieza de corpus, traduccion automatica o anotacion linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor basado en reglas (rule-based), sin red neuronal ni pesos |
| Parametros totales | no disponible (no aplica; no hay pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases; no hay ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (no aplica; no hay pesos que cuantizar) |
| Idiomas soportados | nepalí (ne), escritura devanagari |
| Licencia | Apache-2.0 (codigo) |
| Formato de pesos | no disponible (no hay pesos; reglas en ficheros YAML) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal. kpnorm es un sistema de reescritura basado en reglas que consume ficheros de reglas en YAML (de ahi la unica dependencia, PyYAML) y aplica transformaciones sobre el texto devanagari. Cada regla esta vinculada a una pagina de la *Kalebung Prastavana*, de modo que el motor puede emitir, para cada edicion, la regla, la cita bibliografica y los offsets de caracteres afectados.

Las reglas se transcribieron a partir de imagenes de las paginas del libro con ayuda de un modelo de lenguaje y han sido revisadas en parte por un linguista; queda pendiente una verificacion independiente pagina por pagina. El motor clasifica cada edicion con una accion: `apply` (texto modificado), `suggest` (se reporta pero no se cambia), `abstain` (las reglas entran en conflicto) y `keep` (una pista de contexto indica que la forma es correcta). Esta taxonomia de acciones es la innovacion tecnica principal: permite operar en modo conservador o en modo sugestivo segun la confianza.

## Capacidades

- Normalizacion ortografica del nepalí segun una norma publicada concreta (Kalebung Prastavana).
- Normalizacion de espaciado entre palabras (separacion y union de terminos).
- Trazabilidad completa de cada edicion: regla, pagina del libro y offsets de caracteres.
- Cuatro modos de accion por edicion: apply, suggest, abstain y keep.
- Uso por linea de comandos (entrada por stdin) y como biblioteca Python.
- Funcionamiento determinista y auditable, sin inferencia estocastica.
- No cubre generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Limpieza de corpus nepalíes: normalizar colecciones de textos antes de entrenar modelos o construir indices de busqueda, dejando registro de cada cambio aplicado.
- Preprocesado en traduccion automatica ingles-nepalí: unificar variantes ortograficas de origen para reducir la dispersion lexica que degrada las metricas de traduccion.
- Anotacion linguistica y POS/NER: aplicar una forma canonica antes de anotar, de modo que las mismas palabras no aparezcan con grafias distintas.
- Control de calidad editorial: usar el modo `suggest` para que revisores humanos vean las correcciones propuestas con su justificacion y pagina de referencia, sin modificar el texto automaticamente.
- Construccion de recursos lexicos: generar listas de variantes y formas normalizadas a partir de corpus para diccionarios o glosarios.
- Auditoria de normas ortograficas: al citar regla y pagina, sirve para verificar empiricamente que reglas de la Kalebung Prastavana se cumplen en un corpus dado.
- Integracion en pipelines de PLN de bajos recursos: al ser determinista y ligero (solo PyYAML), se puede ejecutar en cualquier entorno sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Precision | 0,75 | Sobre las frases que el motor modifica, medido en el conjunto usado para ajuste (tuning), frente a las correcciones de un lector sobre 140 frases |
| Precision en conjunto reservado (held-out) | no disponible | Aun no existe cifra de exactitud en held-out |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- No requiere GPU: es un motor de reglas en Python.
- VRAM estimada: 0 GB (no hay pesos).
- CPU: cualquier procesador capaz de ejecutar Python 3.10 o superior.
- Memoria RAM: minima; el coste depende del tamano de los ficheros de reglas YAML cargados, no del texto procesado de forma significativa.
- Despliegue: paquete Python instalable via pip desde el repositorio de GitHub; tambien como comando de linea (`kpnorm`) leyendo de stdin.
- No aplica soporte de vLLM, llama.cpp, Ollama ni TGI, al no existir pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser procesamiento por frases y determinista, la latencia dependera del numero de reglas y de la longitud del texto.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Idioma | Licencia | Trazabilidad |
|---|---|---|---|---|---|
| kpnorm | Normalizador de texto | Reglas con cita de pagina | nepalí | Apache-2.0 | Si (regla, pagina, offsets) |
| Normalizadores Unicode genericos (p. ej. NFKC) | Normalizacion de texto | Estandar Unicode | Multiples | Variable | No |
| Correctores ortograficos neuronales multilingues | Modelo generativo | Red neuronal | Multiples | Variable | No |
| Herramientas de normalizacion especificas de otras lenguas de bajos recursos | Reglas o modelos | Variable | Una lengua | Variable | Rara vez |

No se dispone de una comparativa cuantitativa con alternativas equivalentes para nepalí en la informacion proporcionada.

## Limitaciones y advertencias

- Estado beta: las reglas se transcribieron con ayuda de un modelo de lenguaje y solo se han revisado en parte por un linguista; falta una verificacion independiente pagina por pagina.
- No hay cifra de exactitud en un conjunto reservado (held-out); la precision de 0,75 se midio en el conjunto de ajuste, lo que puede sobreestimar el rendimiento real.
- Solo cubre nepalí en devanagari; no soporta otras lenguas ni otras escrituras.
- No es un modelo de lenguaje: no genera texto, no razona, no hace codigo ni tool calling.
- Al ser basado en reglas, no maneja ambiguedades que la norma no resuelva; en esos casos abstiene o mantiene el texto, lo que puede dejar errores sin corregir.
- La norma aplicada es una convencion concreta (Kalebung Prastavana); textos que sigan otras convenciones ortograficas pueden recibir correcciones no deseadas.
- Licencia Apache-2.0 para el codigo; el proyecto no distribuye el libro, sus imagenes ni el texto OCR, por lo que el uso comercial del codigo es posible, pero la obra de referencia tiene sus propios derechos.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta; ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/nepalibabu/kpnorm
- Repositorio GitHub: https://github.com/anudeep-sh-nlp/nepali-kpnorm
- LinkedIn del autor: https://www.linkedin.com/in/anudeep-sharma-337aa0207
