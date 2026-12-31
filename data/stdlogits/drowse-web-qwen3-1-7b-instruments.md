# stdlogits/drowse-web-qwen3-1.7b-instruments

## Resumen

`stdlogits/drowse-web-qwen3-1.7b-instruments` es un paquete de artefactos auxiliares (no un checkpoint de Transformers) publicado por el usuario stdlogits para la aplicacion web [drowse.ai](https://drowse.ai), una herramienta de interpretabilidad de modelos que se ejecuta en el navegador mediante WebGPU. Los paquetes se cargan junto al modelo base `stdlogits/drowse-web-qwen3-1.7b` y contienen "lentes" (R lens y S lens) ajustadas sobre las activaciones del modelo Qwen3 de 1.7B, asi como lecturas de neuronas y cabezas de atencion por capa.

El problema que resuelve es el analisis interpretativo en cliente: permitir inspeccionar que dice el modelo, que tokens parece haber "leido" y que neuronas o cabezas contribuyen a una representacion, sin salir del navegador. Las lentes se ajustaron sobre el corpus FineWeb-Edu (`sample-10BT`, revision `87f09149`), y los paquetes almacenan matrices y estadisticas ajustadas, no texto del corpus.

Es relevante porque ilustra una tendencia de artefactos de interpretabilidad empaquetados como complementos descargables de una aplicacion, con verificacion de integridad por SHA-256 y revisiones inmutables. El repositorio ocupa 4,4 GB, no registra descargas ni "likes", y su licencia es mixta por componente (`mixed-artifact-licenses`), no una licencia unica sobre todo el contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de artefactos de interpretabilidad para el modelo Qwen3 1.7B; no es un checkpoint con arquitectura propia) |
| Parametros totales | No disponible para el paquete; modelo base asociado de 1,7B parametros |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta por componente (`license: other`, nombre `mixed-artifact-licenses`; ver LICENSES.md) |
| Formato de pesos | Safetensors (matrices ajustadas y estadisticas); artefactos de navegador, no checkpoint de Transformers |
| Tamano del repositorio | 4,4 GB |
| Revision inmutable | Los catalogos de drowse.ai fijan cada descarga a una revision inmutable y verifican el SHA-256 de cada fichero |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de extremo a extremo, sino un conjunto de artefactos derivados de las activaciones internas del modelo Qwen3 1.7B. Concretamente incluye dos lentes:

- **R lens**: lee a que dispone un vector al modelo a decir (proyeccion sobre la direccion de salida esperada).
- **S lens**: identifica que tokens de entrada parece haber "leido" el modelo en una representacion dada.

Adicionalmente, el paquete **Units** contiene lecturas y contrastes por capa para neuronas individuales y cabezas de atencion, ligados a las lentes anteriores y a las estadisticas neutrales del paquete base.

Las lentes se ajustaron sobre el corpus FineWeb-Edu, muestra `sample-10BT` en la revision `87f09149`. Cada manifiesto registra el corpus exacto y su hash, y cada `ATTRIBUTION.md` acredita la fuente. Los paquetes almacenan matrices y estadisticas ajustadas, no texto del corpus. La distribucion se realiza como artefactos para el navegador (WebGPU) a traves de la aplicacion drowse.ai, no mediante la libreria `transformers`. El autor de drowse es a9lim, y el cliente web esta en `stdlogits/drowse.ai`.

## Capacidades

- Lectura de direcciones de salida mediante la R lens: permite inferir que token o atributo inclina una activacion a producir.
- Identificacion de tokens "leidos" mediante la S lens: aproxima la atribucion de contexto en una representacion interna.
- Analisis de neuronas y cabezas de atencion por capa mediante el paquete Units, con lecturas y contrastes ligados a las lentes.
- Ejecucion en navegador con WebGPU a traves de drowse.ai, sin requisito de servidor GPU.
- Verificacion de integridad: el catalogo fija una revision inmutable del repositorio y comprueba el SHA-256 de cada fichero descargado.
- No soporta generacion de texto, tool calling, vision ni audio por si mismo; esas capacidades dependen del modelo base `stdlogits/drowse-web-qwen3-1.7b` con el que se usa.
- No se indica soporte multilingue ni agentes; no disponible.

## Casos de uso

- Depuracion de atribucion de contexto en el navegador: cargar el paquete base y los "instruments" en drowse.ai para inspeccionar con la S lens que tokens de un prompt parecen haber sido leidos por capas concretas, sin enviar datos a un servidor.
- Analisis de "intencion de salida" con la R lens: para un vector dado, comprobar a que token dispone a emitir el modelo, util en diagnostico de prompts y estudio de mecanismos.
- Auditoria de neuronas y cabezas: usar el paquete Units para contrastar activaciones por capa y localizar componentes correlacionados con un comportamiento (por ejemplo, repeticion o alucinacion), con estadisticas neutrales de referencia.
- Educacion e investigacion reproducible: los manifiestos registran corpus y hash de FineWeb-Edu (`sample-10BT`, `87f09149`), lo que permite reproducir los experimentos de ajuste de lentes y documentar la procedencia.
- Despliegue interpretativo sin infraestructura: WebGPU en navegador permite ejecutar las lecturas en equipos cliente sin A100/H100, adecuado para demos o talleres.
- Verificacion de cadena de custodia de artefactos: integrar el catalogo con revisiones inmutables y SHA-256 en un flujo de distribucion para asegurar que los ficheros analizados no han cambiado.
- Compatibilidad con instalaciones antiguas de drowse.ai: este repositorio se conserva para copias del cliente abiertas antes de mover los paquetes a `packs/` en el repo base, por lo que sirve para mantener reproducibilidad de despliegues existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es un modelo para inferencia generativa; requiere ejecutar el modelo base `stdlogits/drowse-web-qwen3-1.7b` (1,7B parametros) con drowse.ai via WebGPU.
- VRAM estimada: no disponible en la informacion proporcionada; depende del formato y cuantizacion del modelo base, no de este paquete (que ocupa 4,4 GB en disco).
- GPU recomendadas: no disponible; drowse.ai usa WebGPU, por lo que el requisito practico es un navegador compatible con WebGPU y una GPU integrada o discreta con esa capacidad.
- Cabe en GPU de consumo: si se ejecuta el modelo base en formato para WebGPU, no se documenta un requisito minimo; no disponible.
- Opciones de despliegue: exclusivamente via drowse.ai (catalogo integrado con verificacion SHA-256). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / paquete | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `stdlogits/drowse-web-qwen3-1.7b-instruments` | Paquete de lentes (R/S) y units para interpretabilidad en navegador | No aplica (modelo base 1,7B) | No disponible | Sin benchmarks | Mixta por componente | Solo via drowse.ai; 0 descargas |
| `stdlogits/drowse-web-qwen3-1.7b` | Modelo base web (Qwen3 1,7B adaptado para WebGPU) | 1,7B | No disponible | Sin benchmarks | No disponible | Hugging Face / drowse.ai |
| Modelos Qwen3 1.7B estandar | Modelo generativo de texto | 1,7B | No disponible | No disponible | No disponible | Hugging Face / librerias de inferencia |

No se dispone de mas datos sobre alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint: no debe cargarse con `transformers`, `vLLM`, `llama.cpp` ni herramientas similares; solo es utilizable a traves de drowse.ai.
- Las lentes estan ajustadas sobre FineWeb-Edu (`sample-10BT`, revision `87f09149`); su fiabilidad fuera de ese dominio no esta documentada.
- La rama `Units` depende de las lentes y de las estadisticas neutrales del paquete base, por lo que su validez esta condicionada a usar las versiones correspondientes.
- Licencia mixta por componente (`mixed-artifact-licenses`): revisar `LICENSES.md` antes de cualquier uso comercial o redistribucion; condiciones aplicables por componente, no una licencia unica.
- Repositorio legado: el propio autor indica que los paquetes se han movido a `packs/` dentro de `stdlogits/drowse-web-qwen3-1.7b` y que este repositorio permanece para copias antiguas de drowse.ai, por lo que puede quedar sin actualizaciones.
- Riesgo de interpretacion erronea: las lecturas de lentes y neuronas son aproximaciones; no documentan tasas de error ni validacion empirica en la informacion disponible.
- No se documentan idiomas, sesgos, ni evaluaciones de alucinacion para este paquete; no disponible.
- 0 descargas y 0 "likes": no hay evidencia de adopcion ni de verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b
- Licencias: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b-instruments/blob/main/LICENSES.md
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio del cliente: https://github.com/stdlogits/drowse.ai
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu (muestra `sample-10BT`, revision `87f09149`)
