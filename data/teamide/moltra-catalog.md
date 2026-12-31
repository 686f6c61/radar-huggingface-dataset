# TeamIDE/moltra-catalog

## Resumen

Moltra catalog (anteriormente Pantheon catalog) es un repositorio de Hugging Face publicado por TeamIDE que no contiene pesos de un modelo, sino un manifiesto firmado: el listado de modelos que una box de Moltra Local puede instalar. Cada entrada del catalogo corresponde a un modelo construido y medido por TeamIDE para una tarjeta (card) concreta, y cada fichero queda fijado por revision de repositorio y hash sha256.

El repositorio distribuye dos artefactos principales: `catalog.json`, el manifiesto, y `catalog.json.minisig`, su firma en formato minisign. Las boxes verifican la firma contra una clave publica embebida en Moltra antes de consumir cualquier entrada, de modo que el catalogo actua como capa de integridad y control de versiones del ecosistema de instalacion de modelos de Moltra.

Es relevante ahora porque Moltra (antes Pantheon) publica los mismos ficheros firmados en dos repositorios, `TeamIDE/moltra-catalog` para builds actuales y `TeamIDE/pantheon-catalog` para builds anteriores al cambio de nombre, lo que convierte este repositorio en la referencia canonica para la resolucion de modelos en despliegues locales de Moltra. El repositorio no declara pipeline, licencia ni idiomas, y no publica arquitectura, parametros ni contexto, al no ser un modelo de lenguaje sino un indice firmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo: es un manifiesto firmado de catalogo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros `catalog.json` y `catalog.json.minisig`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo entrenado, sino un mecanismo de distribucion y verificacion. El componente tecnico central es `catalog.json`, un manifiesto que enumera los modelos instalables en Moltra Local; cada entrada fija el fichero correspondiente por revision de repositorio y por sha256, lo que permite reproducibilidad exacta de lo que se instala.

La integridad se garantiza mediante `catalog.json.minisig`, una firma minisign del manifiesto. Las boxes de Moltra verifican esa firma contra la clave publica incluida en el propio binario antes de usar cualquier entrada del catalogo. No hay datos de entrenamiento, dataset, RLHF ni innovaciones de inferencia que reportar.

## Capacidades

- Distribucion de un listado firmado de modelos instalables en Moltra Local.
- Fijado por revision de repositorio y sha256 de cada fichero del catalogo, con verificacion de integridad en cliente.
- Verificacion criptografica mediante minisign contra una clave publica embebida en Moltra.
- Publicacion duplicada en dos repositorios: `TeamIDE/moltra-catalog` para builds actuales y `TeamIDE/pantheon-catalog` para builds anteriores al renombrado.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni soporte multilingue: no es un modelo.

## Casos de uso

- Instalacion reproducible de modelos en local: una box de Moltra consulta `catalog.json`, verifica `catalog.json.minisig` con la clave publica embebida y descarga el modelo fijado por revision y sha256, eliminando ambiguedad sobre que artefacto se instala.
- Cadena de suministro verificable: el equipo de plataforma puede auditar que modelos ha instalado una box comparando el hash de cada fichero con el manifiesto firmado, lo que permite detectar manipulaciones o derivas de version.
- Compatibilidad retroactiva tras el renombrado de Pantheon a Moltra: los builds anteriores al cambio leen `TeamIDE/pantheon-catalog`, mientras que los actuales leen `TeamIDE/moltra-catalog`, y ambos contienen los mismos ficheros firmados, evitando roturas en despliegues existentes.
- Publicacion controlada de nuevos modelos: TeamIDE anade al catalogo los modelos construidos y medidos para cada card y remite al usuario a la entrada concreta, de modo que la aprobacion de un modelo en produccion se reduce a aceptar una nueva firma del manifiesto.
- Politica de flota y bloqueo de versiones: en entornos con muchas boxes, congelar una revision concreta del catalogo permite fijar la misma version de todos los modelos instalados en toda la flota.
- Automatizacion de pruebas de integracion: un pipeline puede validar que el catalogo publicado en ambos repositorios coincide y que la firma minisign verifica correctamente antes de publicar un build de Moltra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: el repositorio contiene ficheros JSON y una firma minisign de tamano reducido.
- Verificacion de firma y lectura del manifiesto son operaciones locales de coste minimo, aptas para cualquier maquina donde corra una box de Moltra.
- No hay opciones de despliegue de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no hay modelo que servir.
- Latencia y throughput: no disponibles; la verificacion de un manifiesto JSON con minisign es practicamente instantanea.
- El consumo real de VRAM lo determinan los modelos referenciados en el catalogo, cuyos requisitos no se detallan en la informacion disponible.

## Comparativa con modelos similares

| Elemento | TeamIDE/moltra-catalog | TeamIDE/pantheon-catalog | Modelos de lenguaje individuales |
|---|---|---|---|
| Funcion | Manifiesto firmado de modelos instalables | Copia firmada para builds anteriores al renombrado | Pesos de un modelo concreto |
| Formato | `catalog.json` + `catalog.json.minisig` | `catalog.json` + `catalog.json.minisig` | safetensors, GGUF u otros |
| Parametros | no disponible (no aplica) | no disponible (no aplica) | Variable |
| Contexto | no disponible | no disponible | Variable |
| Licencia | no disponible | no disponible | Segun el modelo |
| Descargas / likes | 0 / 0 | no disponible | Variable |

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier evaluacion de calidad de generacion, razonamiento o codigo corresponde a los modelos listados en el catalogo, no a este repositorio.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial de los ficheros del catalogo no puede determinarse con los datos proporcionados.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 18 de diciembre de 2026, con apenas dos semanas de actividad registrada; la adopcion por terceros no esta contrastada.
- La seguridad del catalogo depende de la clave publica embebida en Moltra: si esa clave se compromete, la firma deja de garantizar integridad.
- Los codigos sha256 fijados por revision implican que cualquier actualizacion de un modelo obliga a republicar y refirmar el manifiesto; un catalogo desactualizado bloquea la instalacion de versiones nuevas.
- La existencia de dos repositorios (moltra-catalog y pantheon-catalog) exige comprobar que ambos se mantienen sincronizados y firmados, algo que la model card afirma pero no detalla en cuanto a proceso.

## Enlaces

- Hugging Face (catalogo principal): https://huggingface.co/TeamIDE/moltra-catalog
- Repositorio de Moltra (antes Pantheon): https://github.com/dcherrera/Moltra
- Catalogo para builds anteriores al renombrado: https://huggingface.co/TeamIDE/pantheon-catalog
- Ficheros del catalogo: `catalog.json` y `catalog.json.minisig` en el repositorio de Hugging Face
