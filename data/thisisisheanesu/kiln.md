# thisisisheanesu/kiln

## Resumen

Kiln es un paquete de reconstruccion 3D nativo para CPU distribuido por el autor `thisisisheanesu` bajo el identificador `thisisisheanesu/kiln` en Hugging Face. No es un modelo entrenado desde cero: se trata de un ensamblaje convertido y cuantizado de terceros, concretamente TripoSR (419M parametros, licencia MIT) y U2Net-p (1,1M parametros, Apache-2.0), empaquetados en un formato propietario `.kpk` de 289,7 MB. El repositorio ocupa 0,3 GB en total.

El paquete se completa con `words.bin` (656.673 bytes), un lector de frases en ingles de aproximadamente 600k parametros entrenado con frases de comando sinteticas y publicado bajo licencia MIT. El proyecto se presenta como un motor 3D escrito en Rust para construir, editar y renderizar escenas, con soporte de herramientas MCP (Model Context Protocol) y funcionamiento completamente offline.

Su relevancia no reside en mejoras de calidad generativa frente a los modelos de referencia, sino en la integracion: un unico pack cuantizado, pensado para ejecucion en CPU, que combina reconstruccion 3D a partir de una imagen con un interprete de comandos en lenguaje natural. La propia model card advierte de que el formato es especifico de Kiln y no es un checkpoint compatible directamente con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de TripoSR (reconstruccion 3D) y U2Net-p (segmentacion) en formato propietario `.kpk`; lector de frases independiente en `words.bin` |
| Parametros totales | 419M (TripoSR) + 1,1M (U2Net-p) + aproximadamente 600k (lector de frases) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (no se especifica; el lector de frases procesa comandos sinteticos en ingles) |
| Tipos de cuantizacion | Cuantizacion integrada en el pack CPU-native `kiln.kpk`; los detalles de precision no se especifican |
| Idiomas soportados | Ingles (`en`), solo el lector de frases |
| Licencia | `kiln-component-licenses` (licencia `other`); componentes individuales con licencias separadas: MIT (TripoSR, `words.bin`) y Apache-2.0 (U2Net-p upstream) |
| Formato de pesos | `.kpk` (formato propio de Kiln, 289.730.948 bytes) y `.bin` (`words.bin`, 656.673 bytes); no compatible directamente con Transformers |

## Arquitectura y entrenamiento

Kiln combina dos componentes de terceros que el autor no entrenó desde cero. TripoSR es un modelo de reconstruccion 3D que genera una malla a partir de una sola imagen; U2Net-p es un modelo de segmentacion de primer plano utilizado para preprocesar dicha imagen. Ambos han sido convertidos y cuantizados por el autor en un unico pack `.kpk` orientado a inferencia en CPU, con una arquitectura de serializacion propia que no sigue la convencion de checkpoints de Transformers.

El segundo componente es `words.bin`, un modelo de aproximadamente 600k parametros que actua como lector de frases en ingles. Segun la model card, fue entrenado con frases de comando sinteticas, sin que se publique el corpus de entrenamiento. No se documenta en la informacion disponible el uso de tecnicas de ajuste como RLHF, DPO o instruccion supervisada para ninguno de los componentes. La reconstruccion utiliza una única fotografia de objeto, y la calidad visual depende de la foto, del objeto, de la iluminacion, de las oclusiones y de la geometria detallada.

## Capacidades

- Reconstruccion 3D a partir de una sola imagen de objeto (image-to-3D), mediante el componente TripoSR integrado.
- Segmentacion del objeto en la imagen de entrada mediante U2Net-p, como paso de preprocesado.
- Interpretacion de comandos en lenguaje natural en ingles, con el lector de frases de 600k parametros.
- Construccion, edicion y renderizado de escenas 3D a traves del motor en Rust del proyecto.
- Soporte de herramientas MCP (Model Context Protocol) para integrar el motor en flujos de agentes.
- Ejecucion completamente offline y en CPU, sin dependencia de servicios de inferencia externos.
- Etiquetas think: no aplica; no se describe modo de razonamiento en la model card.
- Capacidades de vision general, audio, tool calling convencional o agentes de multiples pasos: no disponibles como tales; el soporte agentico se limita a la integracion MCP descrita.

## Casos de uso

- Prototipado rapido de activos 3D desde una fotografia: un disenador fotografia un objeto fisico y obtiene una malla inicial con TripoSR en CPU, sin subir la imagen a un servicio externo. Adecuado para borradores y conceptos, no para geometria de calidad final.
- Flujos de trabajo en entornos offline o air-gapped: el pack se ejecuta en local sin acceso a red, lo que encaja en estudios, laboratorios o entornos industriales con requisitos de confidencialidad sobre las imagenes de origen.
- Automatizacion de escenas mediante comandos: el lector de frases en ingles permite lanzar operaciones del motor Rust (crear, mover, editar objetos) con instrucciones textuales en lugar de scripting manual.
- Integracion en agentes basados en MCP: al exponer herramientas via Model Context Protocol, Kiln puede ser invocado por un cliente LLM compatible para ejecutar operaciones de construccion y render de escenas como parte de un flujo mayor.
- Renderizado local de escenas para previsualizacion: el motor Rust permite generar imagenes de la escena montada sin GPU y sin servicios externos, util en pipelines de documentacion o revision interna.
- Generacion de ideas en experiencias interactivas: combinando el lector de frases y la reconstruccion se pueden construir demos donde el usuario describe una escena y el motor la ensambla, siempre que se acepte la limitacion de reconstruccion a partir de una sola imagen.
- Preprocesado de imagenes para catalogos: U2Net-p puede aislar el objeto del fondo antes de la reconstruccion, util para lotes de fotografias de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que Kiln no es un motor de generacion 3D general evaluado de forma independiente y remite a las pruebas de desarrollo descritas en la documentacion del repositorio, sin cifras en la ficha de Hugging Face.

| Metrica | Kiln | TripoSR (referencia) | U2Net-p (referencia) |
|---|---|---|---|
| MMLU | No disponible | No disponible | No disponible |
| HumanEval | No disponible | No disponible | No disponible |
| GSM8K | No disponible | No disponible | No disponible |

## Requisitos de hardware

- Inferencia en CPU: el pack se distribuye como CPU-native y el proyecto se describe en terminos de ejecucion local; no se publican cifras de VRAM ni de RAM pico.
- Memoria recomendada: el pack pesa 289,7 MB en disco y el modelo de referencia TripoSR tiene 419M parametros, por lo que el consumo en RAM sera sensiblemente superior al tamano del archivo; no se especifica el valor exacto.
- GPU recomendadas: no disponibles; el diseno prioriza CPU. No se documenta compatibilidad ni rendimiento en A100, H100, RTX 4090 u otras GPU.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: compilacion e inferencia desde el checkout del repositorio en Rust (instrucciones en el repositorio del proyecto); colocando el pack en `models/kiln.kpk`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card no compara Kiln con otros motores y el componente de reconstruccion es un derivado de TripoSR, por lo que la comparativa relevante es frente al modelo upstream y a enfoques propios (no disponibles en la informacion proporcionada).

| Aspecto | Kiln 0.1.0 | TripoSR (upstream) | Alternativas evaluadas |
|---|---|---|---|
| Parametros | 419M (TripoSR) + 1,1M (U2Net-p) + ~600k (lector) | 419M | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Sin benchmarks publicados | No disponible en esta ficha | No disponible |
| Licencia | Componentes separados: MIT (TripoSR, `words.bin`), Apache-2.0 (U2Net-p upstream) | MIT | No disponible |
| Disponibilidad | Pack `.kpk` + `.bin` en Hugging Face, codigo en GitHub | No disponible en esta ficha | No disponible |

## Limitaciones y advertencias

- Formato propietario: `kiln.kpk` solo funciona con el motor Kiln; no es un checkpoint cargable con Transformers ni con otros runners.
- No es un modelo entrenado por el autor: es una conversion y cuantizacion de TripoSR y U2Net-p; los meritos y limites de calidad son los de los modelos de origen.
- Reconstruccion de una sola imagen: la model card descarta explicitamente la reconstruccion multivista y advierte de que no esta evaluada de forma independiente como generacion 3D general.
- Calidad dependiente de la entrada: fotografia, objeto, iluminacion, oclusiones y geometria detallada condicionan el resultado; no se garantiza malla limpia ni topologia utilizable.
- Idioma: el lector de frases funciona solo en ingles; no se documenta soporte multilingue.
- Licencias separadas: `kiln-component-licenses` agrega componentes con licencias MIT y Apache-2.0, cuyos avisos deben respetarse; antes de uso comercial hay que revisar `THIRD_PARTY_NOTICES.md` y las obligaciones de atribucion de cada componente.
- Sin datos de entrenamiento publicados: no se libera corpus, sesiones, binarios ni fotos originales de entrenamiento, lo que dificulta auditar sesgos o calidad del lector de frases.
- Riesgo de alucinacion geometrica: al reconstruir desde una sola imagen, la parte no visible del objeto se infiere; no hay control documentado sobre la fidelidad del volumen o de la cara oculta.
- Madurez temprana: version 0.1.0, cero descargas y cero likes en Hugging Face en la fecha de publicacion; no existe evidencia publica de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thisisisheanesu/kiln
- Codigo fuente: https://github.com/thisisisheanesu/kiln
- Avisos de terceros y licencias: https://github.com/thisisisheanesu/kiln/blob/0d775011ec6144eec9775b1d31d13b3cb8f02659/THIRD_PARTY_NOTICES.md
