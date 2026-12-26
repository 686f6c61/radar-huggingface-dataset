# NeuroBridgeEDU/translator-en-ro

## Resumen

`NeuroBridgeEDU/translator-en-ro` es la conversión a 8 bits del modelo grande de traducción inglés-rumano de Mozilla, perteneciente al proyecto Firefox Translations (Marian/OPUS-MT). El repositorio lo publica NeuroBridgeEDU para integrarlo en su aplicación, que traduce resúmenes al rumano de forma local, sin depender de una API externa. No es un producto oficial de Mozilla ni cuenta con su respaldo.

Se trata de un modelo especializado exclusivamente en traducción en→ro, no de un modelo de propósito general. No hay creación nueva de entrenamiento: únicamente se redondean los pesos a 8 bits y se empaquetan con gzip, lo que reduce el artefacto a unos 153 MB y lo hace viable en equipos personales.

Su relevancia radica en su despliegue offline y de bajo consumo: al ser un modelo Marian compacto y cuantizado, puede ejecutarse totalmente en local para aplicaciones educativas o de privacidad, sin enviar texto a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (Opus-MT, transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (pesos redondeados), empaquetado en gzip |
| Idiomas soportados | inglés (en) y rumano (ro) |
| Licencia | MPL 2.0 |
| Formato de pesos | `.model.gz` (artefacto Marian comprimido), vocabulario `.spm.gz` en SentencePiece |

El tamaño del repo es de 0,2 GB; el archivo principal `en-ro-large.model.gz` ocupa 152.937.833 bytes.

## Arquitectura y entrenamiento

El modelo original proviene de Mozilla Firefox Translations, del proyecto `mozilla/translations`. Se corresponde con la variante "large" (teacher0) en versión de primavera de 2024, y sigue la arquitectura Marian de tipo transformer encoder-decoder con vocabulario SentencePiece (`.spm`). La conversión de NeuroBridgeEDU no reentrena los pesos: solo aplica cuantización de redondeo a 8 bits y compresión gzip, por lo que la calidad de traducción es la del modelo original de Mozilla.

No se publican detalles sobre número de tokens de entrenamiento, composición del corpus ni técnicas de ajuste (RLHF, DPO u otras). El uso de "teacher0" indica que proviene de un pipeline de destilación de Mozilla para Firefox Translations, pero la ficha no proporciona cifras concretas.

## Capacidades

- Traducción directa de inglés a rumano (texto plano).
- Ejecución totalmente local y offline, pensada para escritorio.
- Compatible con el pipeline de Firefox Translations/Marian.
- Uso de vocabulario SentencePiece para tokenización.
- No incorpora generación abierta, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Idiomas limitados al par en→ro, sin traducción bidireccional ni a terceros idiomas.

## Casos de uso

- Traducción local de resúmenes educativos al rumano: la aplicación NeuroBridgeEDU puede procesar textos cortos sin conexión, manteniendo la privacidad del usuario.
- Herramientas de escritorio con foco en privacidad: al no enviar texto a servidores externos, encaja en entornos que procesan documentos confidenciales.
- Extensión o incrustación en aplicaciones de navegador: el formato Marian/Firefox Translations permite integrarlo en flujos similares a la traducción de páginas en Firefox.
- Traducción de documentación técnica en inglés: es útil para equipos que necesitan versiones rumanas de guías o manuales, revisando luego términos especializados.
- Prototipado rápido de pipelines de traducción: con 153 MB, sirve para validar componentes de traducción en entornos de desarrollo sin infraestructura GPU.
- Localización de contenido web dinámico: puede traducir cadenas y párrafos en aplicaciones antes de un proceso de revisión editorial humana.
- Sistemas de bajo consumo en hardware limitado: su tamaño reducido y cuantización permiten ejecutarlo en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se indica; el artefacto de 153 MB sugiere ejecución por CPU sin problema, con uso de memoria del orden de centenares de megabytes al cargar el modelo, aunque no está cuantificado.
- GPU recomendada: no disponible; no requiere GPU y puede correr en CPU.
- Cabe en GPU consumer de gama baja o incluso en CPU estándar.
- Opciones de despliegue: compatible con Marian/Firefox Translations; no se documenta integración con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroBridgeEDU/translator-en-ro | en→ro | Marian 8-bit | ~153 MB | MPL 2.0 | Hugging Face |
| Modelo original de Mozilla (en-ro large) | en→ro | Marian (formato NPZ) | no disponible | MPL 2.0 | Almacenamiento de Mozilla |
| Opus-MT en-ro de Helsinki-NLP | en→ro | Marian | no disponible en la ficha | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de errores, sobre todo con términos técnicos; recomienda revisar traducciones importantes.
- Las etiquetas "large" y "teacher0" no garantizan calidad superior en todo dominio; no hay benchmarks publicados para verificarlo.
- Traducción estrictamente en→ro; no sirve para rumano→inglés ni para otros idiomas.
- La licencia MPL 2.0 permite uso comercial y modificación, pero impone obligaciones de compartir cambios en los archivos cubiertos y respetar los avisos de licencia.
- No es un producto de Mozilla ni cuenta con su respaldo; no presuponer soporte oficial.
- La cuantización a 8 bits puede introducir pequeñas pérdidas frente al modelo original en NPZ.
- El vocabulario no está incluido en el repositorio: debe descargarse aparte desde la URL de Mozilla indicada en la model card.
- El artículos se empaqueta en gzip, por lo que el despliegue requiere descompresión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuroBridgeEDU/translator-en-ro
- Modelo original (Mozilla): https://storage.googleapis.com/moz-fx-translations-data--303e-prod-translations-data/models/en-ro/spring-2024_SRqS_ljaRxG3ZRcwKYlF9g/teacher0/final.model.npz.best-chrf.npz
- Vocabulario: https://storage.googleapis.com/moz-fx-translations-data--303e-prod-translations-data/models/en-ro/spring-2024_Ov3G4D_DRJa-4qTlILkPhg/exported/vocab.enro.spm.gz
- Proyecto Firefox Translations: https://github.com/mozilla/translations
- Licencia MPL 2.0: https://www.mozilla.org/MPL/2.0/
