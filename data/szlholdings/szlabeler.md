# SZLHOLDINGS/SZlabeler

## Resumen

SZlabeler no es un modelo de inteligencia artificial, sino un puntero público en Hugging Face a un paquete de PyPI. El repositorio, publicado por la organización SZLHOLDINGS, no contiene pesos, datasets ni evaluaciones: solo redirige a la instalación del paquete `SZlabeler==0.0.5` mediante `pip`. Según la propia model card, se trata de un toolkit basado en reglas para clasificación de currículums (resumes), aplicado en ShenZhen.

La relevancia de esta ficha es, por tanto, fundamentalmente aclaratoria: cualquiera que encuentre el repositorio buscando un modelo etiquetador debe saber que no hay un modelo entrenado detrás. No existen datos de arquitectura, parámetros, contexto ni rendimiento porque el artefacto no es un modelo. La licencia declarada es MIT, heredada de la publicación en PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un puntero a un paquete PyPI) |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (sin pesos en el repositorio) |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento que describir. La model card indica explícitamente que el repositorio es un puntero público a un paquete de PyPI y que no contiene pesos, datasets ni evaluación. El paquete referenciado se describe como un toolkit basado en reglas para clasificación de currículums, sin que se detallen en la información disponible los algoritmos concretos, el conjunto de reglas ni el proceso de construcción.

La model card también aclara que la página de inicio del proyecto en PyPI apunta a `https://github.com/helloliuzw/parser`, un repositorio que no pertenece a szl-holdings, y que la tarjeta no reclama autoría de SZL sobre ese proyecto upstream. No se ha publicado información sobre datos de entrenamiento, RLHF, DPO ni innovaciones técnicas.

## Capacidades

- No es un modelo generativo ni discriminativo entrenado; es un puntero a un paquete de software.
- El paquete referenciado se describe como un toolkit basado en reglas para clasificación de currículums.
- No hay soporte documentado de tool calling, function calling ni agentes.
- No hay capacidades multilingües documentadas.
- No hay modo de razonamiento, visión, audio ni ninguna capacidad especial de modelo.
- La única acción soportada documentada es la instalación del paquete: `python -m pip install SZlabeler==0.0.5`.

## Casos de uso

- Clasificación de currículums en procesos de selección: el paquete referenciado, según su resumen en PyPI, aplica reglas para clasificar currículums; podría usarse en un pipeline de cribado inicial en ShenZhen, aunque no se documentan detalles de precisión ni cobertura.
- Descubrimiento de paquetes desde Hugging Face: el repositorio sirve como puntero para localizar la versión publicada en PyPI (`SZlabeler==0.0.5`) y su enlace de instalación.
- Verificación de versión y licencia: la model card permite comprobar la versión publicada y la licencia MIT antes de instalar el paquete en un entorno de producción.
- Auditoría de procedencia: el aviso de boundaries de la tarjeta permite distinguir entre el artefacto de SZL Holdings y el proyecto upstream en `github.com/helloliuzw/parser`, útil para evaluar autoría y responsabilidad.
- Integración en scripts de aprovisionamiento: un `requirements.txt` o un Dockerfile puede fijar la versión `SZlabeler==0.0.5` para reproducibilidad.
- Documentación interna de catálogo: equipos que mantienen un inventario de dependencias pueden usar esta ficha para registrar que el repositorio de Hugging Face no contiene un modelo y evitar confusión en búsquedas de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no se hace ninguna afirmación de benchmark, recuento de descargas ni preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni modelo.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: no aplica como modelo; el paquete se instala con `python -m pip install SZlabeler==0.0.5`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo y no se identifican alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, datasets ni evaluación; no debe tratarse como un modelo de IA.
- La model card advierte de que es únicamente un puntero de descubrimiento y que puede quedar desactualizado respecto a versiones posteriores en PyPI.
- La página de inicio en PyPI apunta a `https://github.com/helloliuzw/parser`, que no es un repositorio de szl-holdings; la tarjeta no reclama autoría de SZL sobre ese proyecto upstream.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque no hay modelo.
- La licencia MIT se declara según lo publicado en PyPI; conviene verificarla en la versión vigente del paquete.
- No se hace ninguna afirmación de preparación para producción ni de rendimiento.
- La versión comprobada en la tarjeta es 0.0.5; debe verificarse la versión actual en PyPI antes de instalar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZlabeler
- Proyecto en PyPI: https://pypi.org/project/SZlabeler/
- Organización SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio upstream en GitHub (no perteneciente a szl-holdings): https://github.com/helloliuzw/parser
