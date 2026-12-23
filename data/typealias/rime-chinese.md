# typealias/rime-chinese

## Resumen

`typealias/rime-chinese` no es un modelo de lenguaje, sino un paquete de datos para motores de métodos de entrada (input methods) basados en RIME (librime). Concretamente, contiene un archivo Apple Archive (`rime.aar`, comprimido con LZFSE) con esquemas y diccionarios compilados mediante `rime_deployer` de librime 1.19.0, orientados al teclado Bolo. El paquete cubre chino simplificado y tradicional, cantonés y varias técnicas de entrada: pinyin, shuangpin, wubi, cangjie, sucheng, trazos, zhuyin y jyutping.

Su relevancia es práctica y de nicho: permite desplegar de forma reproducible un conjunto completo de esquemas RIME listos para producción en el teclado Bolo, con diccionarios sin modificar procedentes de los repositorios oficiales de RIME y datos de conversión de OpenCC. El repositorio tiene un tamaño de 0,0 GB según los metadatos de Hugging Face, 0 descargas y 0 likes en el momento de la consulta.

Al no tratarse de un modelo neuronal, no hay parámetros, contexto, cuantización ni benchmarks aplicables; la ficha documenta la naturaleza real del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (paquete de datos y esquemas para RIME/librime, no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | chino (zh), cantonés (yue) |
| Licencia | LGPL-3.0 (con componentes adicionales bajo CC BY 4.0, ODbL 1.0 y Apache-2.0) |
| Formato de pesos | Apple Archive (`rime.aar`, compresión LZFSE) |
| Motor requerido | librime 1.19.0 (`rime_deployer`) |
| Tamano del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento en el sentido habitual. El artefacto es un conjunto de esquemas YAML y diccionarios de texto compilados por `rime_deployer` de librime 1.19.0 en un único archivo Apple Archive (`rime.aar`) con compresión LZFSE. Los esquemas incluidos son:

- Pinyin QWERTY (simplificado y tradicional): `luna_pinyin_simp`, `luna_pinyin`, procedentes de rime-luna-pinyin.
- Pinyin en teclado de 10 teclas: `bolo_t9`, un álgebra ortográfica propia de Bolo construida sobre Luna Pinyin.
- Shuangpin: `bolo_sp_flypy` (Xiaohe), `bolo_sp_mspy` (Microsoft) y `bolo_sp_zrm` (Ziranma), esquemas propios de Bolo sobre Luna Pinyin.
- Wubi 86: `wubi86`, de rime-wubi.
- Cangjie 5 y Sucheng: `cangjie5`, `quick5`, de rime-cangjie y rime-quick.
- Trazos y Zhuyin: `stroke`, `bopomofo`, de rime-stroke, rime-bopomofo y rime-terra-pinyin.
- Cantonés (Jyutping): `jyut6ping3`, de rime-cantonese.

Los commits de origen documentados son: prelude f841557, essay 231c194, luna-pinyin f37b542, cangjie 09f8650, quick b398117, bopomofo 03edcf1, stroke f82e1d8, terra-pinyin 9883eb4, cantonese 259f0e4 y wubi 3c3ae84. Se comparten además rime-prelude, rime-essay y los datos de conversión de OpenCC. Los diccionarios de los paquetes RIME se incluyen sin modificar; los esquemas `bolo_*` son propios de Bolo y se distribuyen bajo la misma licencia LGPL-3.0.

## Capacidades

- Métodos de entrada para chino simplificado y tradicional mediante pinyin en teclado QWERTY y en teclado numérico de 10 teclas.
- Shuangpin en tres variantes: Xiaohe, Microsoft y Ziranma.
- Entrada por forma de carácter: Wubi 86, Cangjie 5, Sucheng, trazos y Zhuyin (bopomofo).
- Entrada en cantonés mediante Jyutping (`jyut6ping3`).
- Conversión entre variantes de chino y normalización mediante los datos de OpenCC incluidos.
- Compilación reproducible de esquemas y diccionarios con `rime_deployer` de librime 1.19.0.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Teclado Bolo en iOS y macOS: el archivo `rime.aar` se descomprime y se carga directamente en el motor RIME del teclado, ofreciendo de forma inmediata todos los esquemas de entrada chinos sin necesidad de compilar diccionarios en el dispositivo.
- Distribución reproducible de diccionarios RIME: al fijar los commits de origen de cada paquete, un equipo puede reconstruir el mismo conjunto de diccionarios en CI y verificar que no ha habido cambios silenciosos en las fuentes.
- Entrada de cantonés en aplicaciones de mensajería: el esquema `jyut6ping3` permite escribir cantonés con Jyutping en un teclado móvil, algo poco habitual en teclados comerciales.
- Entrada por forma de carácter para usuarios de Wubi o Cangjie: los esquemas `wubi86`, `cangjie5` y `quick5` cubren a usuarios que escriben chino sin usar pinyin, con diccionarios oficiales de RIME.
- Entrada en teclado numérico de 10 teclas: el esquema `bolo_t9` facilita escribir pinyin en teclados compactos o en dispositivos con teclado numérico, mediante el álgebra ortográfica de Bolo sobre Luna Pinyin.
- Normalización de texto chino en pipelines de datos: los datos de OpenCC incluidos permiten convertir entre chino simplificado y tradicional en procesos de preprocesado o de búsqueda.
- Integración en motores RIME de escritorio (fcitx5-rime, ibus-rime, Squirrel, Weasel): los esquemas compilados pueden desplegarse en escritorio para pruebas o para usuarios que quieran el mismo conjunto de diccionarios que en móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de lenguaje, no existen métricas de MMLU, HumanEval, GSM8K ni equivalentes aplicables.

## Requisitos de hardware

- No requiere GPU: es un paquete de datos para un motor de métodos de entrada.
- CPU y memoria: el consumo depende de librime y del conjunto de esquemas cargados; no se han publicado cifras concretas en la información disponible.
- Almacenamiento: el archivo `rime.aar` se descomprime en el dispositivo; el tamaño exacto descomprimido no está disponible (el repositorio figura como 0,0 GB en los metadatos).
- Plataformas de despliegue: cualquier sistema con librime 1.19.0 o compatible, incluidos iOS/macOS (formato Apple Archive), Linux (fcitx5-rime, ibus-rime) y Windows (Weasel).
- Latencia y throughput: no disponible; dependen del motor RIME y del hardware, no del paquete de datos.

## Comparativa con modelos similares

| Artefacto | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `typealias/rime-chinese` | Paquete de esquemas y diccionarios RIME para Bolo | zh, yue | LGPL-3.0 (+ CC BY 4.0, ODbL 1.0, Apache-2.0) | Apple Archive (`rime.aar`) | Incluye esquemas `bolo_*` propios y diccionarios oficiales sin modificar |
| rime-luna-pinyin | Paquete de esquema y diccionario RIME | zh | LGPL-3.0 | YAML y texto | Solo pinyin; fuente de los esquemas Luna Pinyin |
| rime-cantonese | Paquete de esquema y diccionario RIME | yue | CC BY 4.0 (mapas bajo ODbL 1.0) | YAML y texto | Solo cantonés (Jyutping); fuente de `jyut6ping3` |
| rime-wubi / rime-cangjie | Paquetes de esquemas y diccionarios RIME | zh | LGPL-3.0 | YAML y texto | Solo Wubi o Cangjie; fuentes de `wubi86`, `cangjie5`, `quick5` |

La diferencia principal frente a los paquetes individuales de RIME es que este repositorio los agrupa y compila en un único archivo listo para el teclado Bolo, añadiendo los esquemas propios `bolo_t9` y `bolo_sp_*`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; cualquier uso como modelo de IA es incorrecto.
- El formato Apple Archive (`rime.aar`) está orientado a plataformas Apple; en otros sistemas puede requerir herramientas adicionales para desempaquetarlo.
- Depende de librime 1.19.0 para la compilación documentada; versiones distintas del motor pueden comportarse de forma diferente con los esquemas compilados.
- Licencias mixtas: LGPL-3.0 para los paquetes RIME y esquemas `bolo_*`, CC BY 4.0 para rime-cantonese (con `jyut6ping3.maps` bajo ODbL 1.0) y Apache-2.0 para los datos de OpenCC. Es necesario revisar los textos en `licenses/` dentro del archivo antes de redistribuir.
- La licencia LGPL-3.0 impone obligaciones de distribución de código fuente y de permitir la relinkación en obras derivadas; conviene evaluarlo antes de integrarlo en productos propietarios.
- Los diccionarios se incluyen sin modificar respecto a los commits indicados; no hay garantía de actualizaciones ni de soporte del autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso o validación por terceros.
- No se documentan métricas de calidad de predicción (por ejemplo, precisión de candidatos) ni cobertura de vocabulario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/typealias/rime-chinese
- librime: https://github.com/rime/librime
- rime-luna-pinyin: https://github.com/rime/rime-luna-pinyin
- rime-wubi: https://github.com/rime/rime-wubi
- rime-cangjie: https://github.com/rime/rime-cangjie
- rime-quick: https://github.com/rime/rime-quick
- rime-stroke: https://github.com/rime/rime-stroke
- rime-bopomofo: https://github.com/rime/rime-bopomofo
- rime-terra-pinyin: https://github.com/rime/rime-terra-pinyin
- rime-cantonese: https://github.com/rime/rime-cantonese
- rime-prelude: https://github.com/rime/rime-prelude
- rime-essay: https://github.com/rime/rime-essay
- OpenCC: https://github.com/BYVoid/OpenCC
