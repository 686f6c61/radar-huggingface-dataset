# Snaptranslate/firefox-translations-web

## Resumen

`Snaptranslate/firefox-translations-web` es un repositorio de espejo que redistribuye los modelos de traduccion automatica neuronal (NMT) que Mozilla entrena y publica para Firefox Translations, en este caso para el par de idiomas ingles-coreanos en ambos sentidos (en→ko y ko→en). El autor del repositorio es la cuenta Snaptranslate, que copia los artefactos originales para que la pagina web Snap Translate pueda ejecutarlos en el dispositivo del visitante; no es un modelo creado, revisado ni avalado por Mozilla.

El contenido es identico al original: los archivos solo han sido recomprimidos con gzip y renombrados a extension `.bin`, y la model card documenta el SHA-256 de cada archivo sin comprimir para verificar la integridad. El repositorio incluye dos direcciones de traduccion (enko y koen), cada una con fichero de modelo, lexico y vocabularios (srcvocab/trgvocab en un caso, vocab en el otro), con un tamano total de repositorio de aproximadamente 0,1 GB.

Su relevancia radica en que ilustra el patron de despliegue de traduccion en el navegador (ejecucion local, sin enviar el texto a servidores externos) sobre la pila de inferencia de Mozilla Translations, con pesos cuantizados para memoria base y formato intgemm. Es un caso util de estudio para quien quiera integrar traduccion offline en clientes web o extensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de traduccion seq2seq de Mozilla Translations (familia base-memory 3.1); la model card no detalla si usa transformer estandar, detalle de capas ni dimensiones |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en formato intgemm con alphas (cuantizacion entera de 8 bits para inferencia con INTGEMM) y modelo de memoria base; no se detallan otros esquemas |
| Idiomas soportados | Ingles (en) y coreano (ko), direcciones en→ko y ko→en |
| Licencia | Mozilla Public License 2.0 (MPL-2.0) |
| Formato de pesos | Archivos binarios `.bin` recompresos con gzip, derivados de los artefactos de Mozilla: `model.enko.intgemm.alphas.bin`, `model.koen.intgemm.alphas.bin`, lexicos `lex.50.50.enko.s2t.bin` y `lex.50.50.koen.s2t.bin`, y vocabularios SentencePiece `.spm` (`srcvocab.enko.spm`, `trgvocab.enko.spm`, `vocab.koen.spm`) |

## Arquitectura y entrenamiento

La informacion disponible indica que estos modelos proceden del pipeline de entrenamiento e inferencia de Mozilla Translations (repositorio `mozilla/translations`) y de la lista oficial de modelos de Firefox (`mozilla.github.io/translations/firefox-models/`). Los ficheros corresponden a la version 3.1 de la familia "base-memory", con pesos cuantizados en intgemm y ficheros de vocabulario en formato SentencePiece. El repositorio espejo no anade ni modifica el entrenamiento: solo reempaqueta los binarios originales y proporciona el SHA-256 de las versiones sin comprimir.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas concretas de la arquitectura (mecanismos de atencion, decodificacion, destilacion, etc.). Toda esa informacion habria que consultarla en la documentacion de Mozilla Translations, que no se detalla en la model card.

## Capacidades

- Traduccion automatica neuronal ingles→coreano y coreano→ingles, con salida de texto en el idioma destino.
- Ejecucion completamente local en el navegador del usuario mediante la pila de inferencia de Mozilla Translations (no requiere servidor).
- Uso de un modulo de lexico (`lex.bin`) especifico para cada direccion, pensado para la gestion de vocabulario y consistencia terminologica.
- Tokenizacion y detokenizacion mediante modelos de vocabulario SentencePiece (`.spm`).
- No se indica soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento; las capacidades declaradas se limitan a la traduccion de texto bilingue.

## Casos de uso

- Traduccion en el navegador sin servidor: un cliente web como Snap Translate puede cargar los binarios en local y traducir texto entre ingles y coreano sin enviar el contenido a infraestructura externa, lo que reduce latencia y exponacion de datos personales.
- Extensiones de navegador tipo Firefox Translations: integrar el par en→ko y ko→en en una extension que traduzca paginas web completas directamente en el dispositivo.
- Traduccion de formularios y mensajes en aplicaciones web: para entornos con usuarios coreanos e ingleses, es posible traducir etiquetas, mensajes de error y ayuda contextual en el cliente sin coste de API.
- Sitios web estaticos multilingues con traduccion bajo demanda: activar la traduccion solo cuando el visitante la solicite, descargando los binarios desde el CDN o el propio host del sitio.
- Estudios de privacidad y traduccion local: escenario de investigacion donde se evalua un modelo compacto de traduccion ejecutado en el cliente sin que el texto salga del dispositivo.
- Base de pruebas para la pila de Mozilla Translations: validar la integracion de intgemm, lexicos y vocabularios SentencePiece en un proyecto propio, usando los SHA-256 publicados para comprobar la integridad de los artefactos.
- Traduccion de contenidos de comunidad o documentacion tecnica en ingles y coreano: si el volumen es bajo y no se requiere calidad de produccion, la ejecucion local evita dependencias de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud; el repositorio completo ocupa aproximadamente 0,1 GB y los pesos estan cuantizados para memoria base (intgemm), lo que indica una huella de memoria muy reducida y apta para CPU y navegador.
- GPU recomendadas: no disponibles; el diseno de Firefox Translations se orienta a inferencia en CPU del cliente, no a GPUs dedicadas.
- Cabe en consumer GPU: previsiblemente si, dado el tamano cuantizado del artefacto, pero no se proporcionan requisitos de VRAM concretos.
- Opciones de despliegue: pila de inferencia de Mozilla Translations (`mozilla/translations`); el repositorio no documenta integracion con vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada sobre otros modelos de traduccion en el navegador o pares en↔ko de tamano similar (parametros, contexto, rendimiento o licencia). La comparativa con alternativas como otros modelos de Firefox Translations, Opus-MT o NLLB queda como "no disponible" hasta contar con sus fichas y metricas.

## Limitaciones y advertencias

- Repositorio no oficial: no esta creado, revisado ni avalado por Mozilla; es una copia reempaquetada de artefactos de Firefox Translations.
- Cobertura linguistica limitada a ingles y coreano, y solo en las direcciones en→ko y ko→en.
- No se publican metricas de calidad (BLEU, COMET, chrF) ni evaluaciones de sesgo; se desconoce el comportamiento en dominios especializados.
- Riesgo de alucinacion y de traducciones inexactas inherente a un modelo NMT de memoria base y cuantizado; no debe usarse en contextos legales, medicos o de seguridad sin revision humana.
- Formato de pesos no estandar: los `.bin` recompresos con gzip y las fuentes `.spm` requieren la pila de inferencia de Mozilla Translations, no son directamente compatibles con frameworks como Transformers, vLLM o llama.cpp.
- Verificar integridad antes de usar: comprobar los SHA-256 incluidos en la model card tras descomprimir, ya que gzip anade una capa adicional sobre los artefactos.
- Licencia MPL-2.0: permite uso comercial y modificacion, pero impone obligaciones de copyleft sobre los ficheros cubiertos y requisitos de distribucion de codigo fuente de las modificaciones; revisar los terminos antes de integrarlo en productos propietarios.
- No se documentan requisitos de atribucion adicionales ni cambios respecto al original; cualquier actualizacion futura de los modelos de Mozilla no se reflejara automaticamente en este espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snaptranslate/firefox-translations-web
- Pagina de Snap Translate: https://snaptranslate.net/en/translate/
- Pipeline de entrenamiento e inferencia de Mozilla Translations: https://github.com/mozilla/translations
- Lista oficial de modelos de Firefox Translations: https://mozilla.github.io/translations/firefox-models/
- Texto de la licencia MPL-2.0: https://mozilla.org/MPL/2.0/
