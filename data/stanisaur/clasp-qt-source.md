# stanisaur/clasp-qt-source

## Resumen

Este repositorio de Hugging Face, `stanisaur/clasp-qt-source`, no es un modelo de inteligencia artificial: es un paquete de codigo fuente de la biblioteca Qt 6.11.1 publicado por Fortune and Providence Ltd para cumplir con las obligaciones de la licencia GNU LGPL v3 sobre las aplicaciones moviles CLASP. El repositorio contiene los archivos fuente originales de Qt sin modificar, cuatro parches propios para la compilacion en iPhone, instrucciones para compilar Qt en iPhone y Android, y los textos completos de las licencias LGPL y GPL v3. No incluye ningun archivo del codigo propio de CLASP, que no es open source.

La relevancia de este repositorio es exclusivamente legal y de cumplimiento de licencias: permite a terceros reemplazar las bibliotecas Qt en las aplicaciones CLASP por una version propia y realizar ingenieria inversa para depurarla, tal como exige la LGPL v3. Para los desarrolladores que usan aplicaciones basadas en Qt y necesitan auditar la cadena de dependencias, este paquete documenta exactamente que version de Qt y que parches se usaron.

No contiene pesos, arquitectura, datos de entrenamiento ni capacidades de inferencia. Cualquier ficha de evaluacion de modelo es aplicable solo en la medida en que este repositorio aparece indexado bajo etiquetas que tambien se usan para modelos, lo que puede generar confusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; paquete de codigo fuente de Qt 6.11.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | no disponible (archivo ZIP de codigo fuente: `Qt-6.11.1-phone-source.zip`) |

## Arquitectura y entrenamiento

No aplica. No se trata de un modelo entrenado ni de una red neuronal: es una distribucion de codigo fuente de Qt 6.11.1 con cuatro parches para la compilacion en iPhone, instrucciones para iPhone y Android, y los textos de las licencias LGPL y GPL v3. El tamano del repositorio es de aproximadamente 0,1 GB.

El autor indica explicitamente en la model card que no es un modelo de aprendizaje automatico.

## Capacidades

- Distribucion de codigo fuente de Qt 6.11.1 para su compilacion en iPhone y Android.
- Inclusión de cuatro parches propios del autor para la compilacion en iPhone.
- Instrucciones de compilacion (punto de partida: `README.md` dentro del ZIP).
- Textos integros de LGPL y GPL v3.
- No incluye ninguna funcionalidad de generacion de texto, razonamiento, codigo generativo, tool calling, agentes, vision o audio, porque no es un modelo de IA.

## Casos de uso

- Auditoria de cumplimiento LGPL: un equipo legal o de ingenieria de Fortune and Providence Ltd utiliza el repositorio como evidencia de cumplimiento ante terceros que solicitan el codigo fuente de las bibliotecas Qt enlazadas en las apps CLASP.
- Reemplazo de la biblioteca Qt en la app: un desarrollador puede compilar su propia version de Qt (por ejemplo, con mitigaciones de seguridad adicionales) usando los parches e instrucciones incluidas y sustituirla en la aplicacion.
- Depuracion mediante ingenieria inversa: al poder recompilar Qt, es posible ejecutar la app CLASP contra una version instrumentada de Qt para diagnosticar fallos en produccion.
- Reproducibilidad de builds: el paquete fija exactamente la version de Qt (6.11.1) y los parches aplicados, lo que permite reconstruir el mismo entorno de compilacion en iPhone y Android.
- Referencia para otros desarrolladores de apps moviles con Qt: sirve como plantilla de como estructurar la publicacion de fuentes de Qt para cumplir con LGPL v3 en aplicaciones propietarias.
- Obtencion de archivos de enlace: el autor ofrece por correo (support@fortuneandprovidence.co.uk, indicando el numero de build de los ajustes de la app) los archivos compilados necesarios para volver a enlazar la app, lo que facilita un proceso de reenlazado completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se aplica: el repositorio no es un modelo de IA y no dispone de metricas de evaluacion.

## Requisitos de hardware

- No aplica para inferencia, al no ser un modelo de IA.
- Para compilar Qt 6.11.1 para iPhone y Android se necesita un entorno de desarrollo con las herramientas de Qt y Xcode/Android SDK correspondientes; el repositorio no detalla requisitos de hardware.
- No hay estimaciones de VRAM, latencia ni throughput, ni despliegue en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

No disponible. No existe un modelo de IA comparable porque el repositorio no es un modelo de aprendizaje automatico. Como referencia de paquetes de codigo fuente de Qt, estaria dentro de la categoria de distribuciones de cumplimiento LGPL de aplicaciones moviles, sin modelos comparables identificados en la informacion.

## Limitaciones y advertencias

- No es un modelo de IA: no debe ser tratado ni evaluado como tal.
- No contiene codigo fuente propio de CLASP; la aplicacion no es open source y este repositorio no permite auditarla directamente.
- La licencia es LGPL-3.0 y se aplica al codigo fuente de Qt; el uso comercial del codigo de Qt esta permitido bajo LGPL v3 con las obligaciones tipicas (notificar modificaciones, incluir avisos, permitir reenlazar).
- Los archivos compilados necesarios para reenlazar la app no estan en el repositorio: deben solicitarse por correo a support@fortuneandprovidence.co.uk indicando el numero de build.
- La compilacion en iPhone requiere, ademas del codigo fuente, las herramientas de Apple (Xcode) y el entorno adecuado; los cuatro parches son especificos del autor y pueden no ser validos para otras versiones de Qt.
- No hay informacion sobre idiomas, rendimiento, sesgos ni alucinaciones porque no aplica.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/stanisaur/clasp-qt-source
- Contacto del autor para archivos de reenlazado: support@fortuneandprovidence.co.uk (indicar el numero de build de los ajustes de la app)
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion proporcionada.
