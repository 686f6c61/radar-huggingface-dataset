# wite-tech/clarvia-phonemizer

## Resumen

clarvia-phonemizer es un fonemizador (G2P, *grapheme-to-phoneme*) para turco desarrollado por wite-tech, publicado bajo licencia Apache 2.0. Convierte texto escrito en turco en una secuencia de fonemas con marcas de acentuación, e incorpora de forma integrada la normalización de texto: expande números de cuenta, teléfono, fechas, horas, importes monetarios, unidades, direcciones, códigos, matrículas, correos electrónicos y abreviaturas tal y como los pronunciaría una persona. No es un modelo neuronal con pesos entrenados, sino un motor determinista de reglas que actúa como front-end del modelo TTS clarvia-tts-tiny (4,5 millones de parámetros).

Su relevancia práctica está en la eficiencia de despliegue: el núcleo está escrito en C++20 sin dependencias y se compila a cuatro objetivos (WebAssembly de 74,7 KB, SwiftPM para iOS/macOS, JNI/CMake para Android y una ruta rápida en Python vía `ctypes`), además de ofrecer una implementación pura en Python sin dependencias. Frente a soluciones basadas en Pyodide en el navegador, reduce el tamaño del fonemizador más de 175 veces en bruto y más de 217 veces en brotli, con arranque instantáneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor determinista de reglas (normalizacion + G2P) en C++20 sin dependencias, con implementacion pura en Python |
| Parametros totales | no disponible (no es un modelo neuronal; el repositorio ocupa 0,0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (procesa frases completas; velocidad de ~50.475 frases/s en WASM y ~239.000 frases/s por C ABI) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos: nucleo C++20 (WASM, `.so`/`.dylib` de ~185 KB), modulo SwiftPM y paquete de Python instalable desde el repositorio |

## Arquitectura y entrenamiento

El componente combina dos etapas. La primera es un normalizador de texto que resuelve variantes tipográficas del turco (sufijos tras números como `4'ünde`, mayúsculas sostenidas, abreviaturas de dirección según el contexto, escalas tipo `1,5 milyon TL`, romanos y ordinales) y produce la cadena "hablada". La segunda es el conversor de grafemas a fonemas, que emite símbolos SAMPA/X-SAMPA con marcas de acento (por ejemplo, `<bos> d ø ɾ d ˈy <sp> s e tʃ ˈi n <eos>`), un vector de estrés por vocal y los `ids` de token esperados por el modelo TTS.

No se ha publicado información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, porque no existe entrenamiento de red neuronal: el comportamiento deriva de reglas lingüísticas codificadas. La innovación técnica destacable es la portabilidad: un único núcleo freestanding en C++20 detrás de `native/include/clarvia_phonemizer.h`, con C ABI compartida, que mantiene la interfaz del fonemizador inglés `dizione` (de tiny-voca).

## Capacidades

- Normalización de números de cuenta, abonado e instalación (`Abone numaranız 04815162.`).
- Códigos de registro y ticket (`MOCK-20260805-0417`), códigos de verificación y números de identidad turcos de 11 dígitos.
- Teléfonos nacionales (formato 3-3-2-2) e internacionales con prefijo `+90`.
- Direcciones en estilo de registro catastral, abreviaturas de calle resueltas por contexto (`Sk.` frente a `Sokağı`).
- Fechas ISO, fechas con sufijos y rangos horarios (`12:25-16:25`).
- Moneda (lira turca y kuruş, precios unitarios `TL/kWh`, dólar y euro), escalas, porcentajes, unidades y temperaturas.
- Nombres de modelos, letras con números (`A320`, `5G`, `4K`), versiones de software, matrículas, correos y dominios web.
- Ordinales, numerales romanos, distributivos, decimales y signos (`~`, `+`, `=`).
- Siglas: tanto deletreadas (`KDV` → `ka de ve`) como leídas como palabra (`NATO`, `ODTÜ`, `USB`).
- Instituciones expandidas a su nombre completo (`EPDK`, `PTT`, `A.Ş.`).
- Salida estructurada: texto normalizado, fonemas, símbolos, `ids` para el modelo TTS y máscara de estrés.
- Ejecución en navegador sin Pyodide, en iOS/macOS, en Android y en Python con ruta rápida nativa y retorno automático a Python puro.

## Casos de uso

- Atención al cliente telefónica con TTS: el fonemizador expande números de abonado, códigos de verificación y saldos antes de sintetizar, de modo que el usuario oye "dört sekiz iki, dokuz bir üç" en lugar de leer dígitos sueltos. Es adecuado porque la normalización de códigos y números de cuenta está integrada en la misma pasada.
- Lectura de notificaciones bancarias y de facturación: convierte `1.250,50 TL`, `%18` o `569,4 TL/kWh` en la frase hablada correcta, incluyendo kuruş y precios unitarios, algo crítico en turco por el orden de la coma decimal.
- Navegación y avisos de dirección con TTS en dispositivos móviles: resuelve abreviaturas catastrales (`MH.`, `Sk.`, `No:`, `Kat:`, `Daire:`) y las expande a su forma hablada; puede ejecutarse embebido vía SwiftPM o JNI sin dependencias externas.
- Asistentes de voz en el navegador: el binario WASM de 74,7 KB (28,4 KB gzip) permite fonemizar en cliente con arranque instantáneo, sin cargar el entorno Python de 13,86 MB que exigiría Pyodide.
- Logística y seguimiento de envíos: normaliza códigos alfanuméricos (`MOCK-20260805-0417`) para locuciones de estado, separando letras deletreadas de grupos numéricos agrupados.
- Accesibilidad y lectores de pantalla en turco: soporta mayúsculas sostenidas, siglas institucionales y ordinales, lo que permite generar lecturas consistentes de interfaces y documentos administrativos.
- Generación de datos para entrenamiento de TTS: la salida `symbols`/`ids`/`stress` sirve para alinear transcripciones y fonemas en corpus turcos, con un rendimiento de decenas de miles de frases por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad lingüística (tasa de error de fonemas, comparativas con otros fonemizadores turcos) en la información disponible. Los únicos datos medidos son de rendimiento y tamaño:

| Metrica | Valor |
|---|---|
| WebAssembly + JS/TS (Node 22, heap de 576 KB) | 50.475 frases/s; 74,7 KB raw (28,4 KB gz / 24,5 KB br) + 4,3 KB JS |
| iOS/macOS (SwiftPM, C ABI) | ~239.000 frases/s |
| Android (JNI/CMake, C ABI) | ~239.000 frases/s |
| Ruta rápida en Python (`ctypes`) | 155.601 frases/s (3,6-4,7 veces la implementación en Python puro) |
| Ahorro frente a Pyodide en navegador | >175x en bruto y >217x en brotli (79,0 KB raw / 25,7 KB brotli en total) |

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal ni pesos que cargar.
- CPU: cualquier procesador moderno; en navegador basta un heap WASM de 576 KB según la medición del autor.
- GPU: no requiere GPU; no se beneficia de aceleración gráfica.
- Cabe en cualquier dispositivo, incluidos móviles iOS/Android y navegadores, gracias a los objetivos nativos y WASM.
- Despliegue: `pip install git+https://huggingface.co/wite-tech/clarvia-phonemizer` (Python), SwiftPM (`ClarviaPhonemizer`), Gradle/JNI en Android, y `wasm/clarvia_phonemizer.wasm` con `js/clarvia-phonemizer.mjs` en web. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo generativo.
- Latencia y throughput: ~239.000 frases/s por C ABI, 155.601 frases/s en Python nativo y 50.475 frases/s en WASM sobre Node 22.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clarvia-phonemizer | Normalizador + G2P determinista (C++20/Python/WASM) | Turco | no aplica (frase completa) | Apache 2.0 | Hugging Face + WASM + SwiftPM + JNI |
| dizione (tiny-voca) | Fonemizador determinista | Inglés | no aplica | no disponible en la informacion | GitHub (`n4ze3m/dizione`) |
| espeak-ng | G2P multilenguaje con reglas | Más de 100 idiomas, incluido turco | no aplica | GPLv3 (según el proyecto upstream) | Repositorio público |
| Piqo/Piper phonemizers basados en eSpeak | G2P con reglas | Multilenguaje | no aplica | depende del proyecto, habitualmente GPLv3 o MIT | Repositorios varios |

La ventaja diferencial de clarvia-phonemizer frente a eSpeak-ng en turco es la normalización de texto específica del país (lira/kuruş, direcciones catastrales, números de identidad, siglas institucionales) y el tamaño mínimo del paquete WASM. Su desventaja es que solo cubre turco.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma: turco. No debe utilizarse para otros idiomas sin un fonemizador adicional.
- Al ser un sistema de reglas, los casos no contemplados (neologismos, jerga no estándar, nombres propios extranjeros, dialectos) pueden producir expansiones incorrectas; no hay un mecanismo estadístico de respaldo.
- Riesgo de normalización ambigua: la resolución de abreviaturas depende del contexto y puede fallar en textos sin estructura administrativa o con abreviaturas propias de un dominio no modelado.
- El repositorio tiene un tamaño declarado de 0,0 GB y 0 descargas en el momento de la consulta; la madurez del proyecto y su mantenimiento a largo plazo no están contrastados.
- La licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay cláusulas de uso restringido conocidas.
- La model card original está truncada en la información disponible, por lo que podrían existir secciones adicionales (índice de fonemas, notas de integración con clarvia-tts-tiny) no recogidas aquí.
- En producción conviene validar manualmente el resultado de `normalize()` antes de fonemizar, ya que un error de expansión numérica se propaga directamente a la locución sintetizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wite-tech/clarvia-phonemizer
- Instalación directa: `pip install git+https://huggingface.co/wite-tech/clarvia-phonemizer`
- Modelo TTS asociado: https://huggingface.co/wite-tech/clarvia-tts-tiny
- Proyecto de referencia dizione: https://github.com/n4ze3m/dizione
- Proyecto de referencia tiny-voca: https://github.com/n4ze3m/tiny-voca
