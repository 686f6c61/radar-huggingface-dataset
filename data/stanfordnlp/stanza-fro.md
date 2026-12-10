# stanfordnlp/stanza-fro

## Resumen

Stanza-fro es el paquete de modelos lingüísticos de Stanza para francés antiguo (código ISO 639-3 `fro`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, ofreciendo modelos de procesamiento del lenguaje natural de última generación para más de 70 idiomas, incluidos idiomas históricos como el francés antiguo.

Este repositorio concreto contiene los pesos del pipeline de Stanza para `fro`, etiquetados como `token-classification` en Hugging Face. El paquete incluye los componentes de tokenización, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades para textos en francés antiguo. La versión del modelo es la 1.16.0, y el repositorio ocupa aproximadamente 4,1 GB.

El modelo resulta relevante para investigadores en humanidades digitales, filología románica y lingüística histórica que necesitan procesar corpus de francés medieval de forma automatizada. La licencia Apache 2.0 permite su uso comercial y su integración en pipelines de investigación sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de Stanza (tokenización, POS, lematización, dependencias y NER basados en redes neuronales; arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Francés antiguo (`fro`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (formato propio de la librería `stanza`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un toolkit de análisis lingüístico que encadena varios modelos neuronales especializados: tokenización, etiquetado POS y rasgos morfológicos, lematización, análisis de dependencias y reconocimiento de entidades nombradas. La arquitectura interna de cada componente no se detalla en la model card; Stanza emplea habitualmente redes BiLSTM y, en versiones recientes, modelos basados en transformers para algunas tareas. El paquete `stanza-fro` agrupa todos estos componentes para el francés antiguo.

No se proporciona información sobre el volumen de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas para este idioma en la información disponible. El modelo se distribuye como parte de la versión 1.16.0 de Stanza y se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización de texto en francés antiguo.
- Etiquetado morfosintáctico (POS) y rasgos morfológicos.
- Lematización de formas del francés medieval.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en crudo dentro del pipeline de Stanza.
- Integración con la librería Python `stanza` para el procesamiento por lotes.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Filología digital: procesar corpus de textos franceses medievales (chansons de geste, romances, crónicas) para obtener anotaciones POS, lemas y dependencias que faciliten búsquedas lingüísticas y estudios de evolución del léxico.
- Creación de corpus anotados: generar árboles de dependencias y etiquetas morfológicas para entrenar o evaluar otros modelos aplicados al francés antiguo.
- Análisis de entidades históricas: extraer nombres de personas, lugares y organizaciones en textos medievales para construir índices onomásticos o bases de datos prosopográficas.
- Humanidades digitales y docencia: anotar automáticamente textos de dominio público para su uso en cursos de filología románica o lingüística histórica.
- Investigación en lingüística diacrónica: comparar estructuras sintácticas y distribuciones léxicas entre el francés antiguo y el francés moderno usando anotaciones homogéneas.
- Pipelines de preservación documental: procesar digitalizaciones de manuscritos transcritos y enriquecerlos con metadatos lingüísticos para archivos y bibliotecas digitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamaño del repositorio (4,1 GB) incluye todos los componentes del pipeline, pero la huella en memoria de cada componente individual no se especifica.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU y en GPU; para corpus grandes se recomienda una GPU con al menos 8 GB de VRAM, aunque este dato no lo confirma el autor.
- Compatibilidad con GPU de consumo: probable en CPU o GPU de gama media, dado que los componentes de Stanza suelen ser ligeros, pero no se dispone de cifras oficiales.
- Opciones de despliegue: librería Python `stanza` (instalación vía pip), con soporte para CPU y GPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-fro | Francés antiguo (`fro`) | Pipeline lingüístico completo (tokenización, POS, lemas, dependencias, NER) | Apache 2.0 | no disponible | Hugging Face, librería Stanza |
| stanfordnlp/stanza-frm | Francés medio (`frm`) | Pipeline lingüístico completo | Apache 2.0 | no disponible | Hugging Face, librería Stanza |
| stanfordnlp/stanza-fr | Francés moderno (`fr`) | Pipeline lingüístico completo | Apache 2.0 | no disponible | Hugging Face, librería Stanza |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para francés antiguo (`fro`); su uso con francés moderno u otras lenguas producirá resultados degradados.
- No se documentan sesgos específicos, pero al tratarse de un corpus histórico es probable que herede sesgos de los textos medievales empleados en el entrenamiento.
- Riesgo de alucinación: al ser un modelo de etiquetado y análisis, no genera texto libre, pero puede producir anotaciones incorrectas en formas léxicas poco frecuentes o en textos con ortografía muy variable.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los corpus subyacentes si se redistribuyen los pesos.
- No se especifican limitaciones de longitud de contexto; el rendimiento puede degradarse en documentos muy largos o con estructura no estándar.
- El repositorio se actualiza automáticamente; conviene fijar la versión (v1.16.0) en producción para garantizar la reproducibilidad.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-fro
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
