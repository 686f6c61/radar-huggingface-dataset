# xyrod6/Sleight-2B-GGUF

## Resumen
Sleight-2B-GGUF es la version cuantizada en formato GGUF de Sleight-2B, un modelo multimodal pequeno desarrollado por xyrod6 y orientado a computer use y agentes de interfaz grafica (GUI) en macOS y Windows. El modelo procesa una descripcion textual de los controles disponibles en pantalla (cada uno etiquetado con una letra) y responde con la letra del control que conviene activar a continuacion: sobre que hacer clic, donde escribir o que atajo pulsar.

Con 1.942.653.248 parametros segun los metadatos del Hub, el modelo prioriza latencia baja (61 ms por paso en Q8_0 y 63 ms en Q4_K_M segun el autor) sobre capacidades generales de conversacion. La distribucion incluye dos cuantizaciones (Q8_0 de 2.1 GB y Q4_K_M de 1.3 GB) mas un proyector multimodal mmproj en F16 de 0.7 GB necesario para capturas de pantalla.

Su relevancia actual radica en que permite ejecutar agentes de automatizacion de escritorio en hardware de consumo mediante llama.cpp y sus derivados, con licencia Apache 2.0. El repositorio es muy reciente (creado el 29 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.942.653.248 segun metadatos del Hub |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M; proyector mmproj en F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj GGUF para vision) |

## Arquitectura y entrenamiento
No se proporcionan detalles en la informacion disponible sobre la arquitectura interna del transformer, el numero de capas, la dimension de los embeddings, el mecanismo de atencion ni el componente de vision empleado. La model card indica unicamente que el modelo es multimodal (pipeline image-text-to-text) y que el proyector mmproj es necesario para procesar capturas de pantalla.

Tampoco se detallan el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El modelo base es xyrod6/Sleight-2B y esta ficha describe su version cuantizada.

## Capacidades
- Seleccion de acciones en entornos de escritorio: dado un inventario de controles etiquetados con letras, el modelo devuelve la letra del control a activar.
- Soporte para acciones de clic, escritura y atajos de teclado en macOS y Windows.
- Procesamiento de capturas de pantalla mediante el proyector multimodal mmproj.
- Integracion con llama.cpp, llama-server y aplicaciones basadas en esta biblioteca.
- Capacidad conversacional segun las etiquetas del Hub.
- Modelo unicamente en ingles; no se declara soporte multilingue.

## Casos de uso
- Automatizacion de escritorio en macOS y Windows: un agente externo enumera los controles de la pantalla y llama a Sleight-2B para decidir el siguiente paso. La latencia de 61-63 ms por paso lo hace viable en bucles de decision interactivos.
- Herramientas de accesibilidad: para usuarios con movilidad reducida, el modelo puede proponer acciones sobre la interfaz a partir de la descripcion de los controles disponibles, canalizando la accion a traves de la API de accesibilidad del sistema.
- RPA ligera en equipos de sobremesa: sustituir scripts fragiles por un bucle donde Sleight-2B elige el control objetivo en formularios y dialogos, con el mmproj para resolver casos donde el texto no basta.
- Testing de escritorio asistido por IA: generar trazas de pasos sobre una aplicacion a partir de los controles expuestos, utiles para documentacion o reproduccion de flujos.
- Asistentes locales de bajo coste: al ocupar 1.3-2.1 GB en cuantizacion, puede convivir con otros procesos en GPUs de consumo y ejecutarse sin conexion gracias a llama.cpp.
- Prototipado rapido de agentes GUI: el autor facilita hand.py para construir el prompt de letras, lo que reduce el trabajo de integracion en pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Q8_0 | Q4_K_M |
|---|---|---|
| Pasos correctos (de 700) | 652 | 650 |
| Tiempo mediano por paso (Apple M5 Max) | 61 ms | 63 ms |
| Tamano del archivo | 2.1 GB | 1.3 GB |

La comparativa con modelos externos (MMLU, HumanEval, GSM8K u otros) no esta disponible en la informacion proporcionada. Los datos de la tabla corresponden a la prueba propia del autor sobre pasos individuales en un Apple M5 Max.

## Requisitos de hardware
- VRAM estimada: aproximadamente 2.1 GB para Q8_0 y 1.3 GB para Q4_K_M; anadir 0.7 GB si se necesita el proyector mmproj en F16.
- GPU recomendadas: no se especifican. Por tamano, el modelo cabe en GPUs de consumo de gama media-alta (RTX 4090, RTX 3080, RTX 4060 Ti con holgura) y en sistemas Apple Silicon con memoria unificada.
- Despliegue: llama.cpp y llama-server; existe una version MLX de 6 bits para Mac que, segun el autor, es unas dos veces mas rapida.
- Latencia: 61 ms por paso en Q8_0 y 63 ms en Q4_K_M (mediana en Apple M5 Max).
- Comando de arranque indicado por el autor: `llama-server -hf xyrod6/Sleight-2B-GGUF:Q8_0`.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencias de la misma categoria (agentes GUI de tamano pequeno), podrian considerarse modelos como UI-TARS o Ferret-UI, pero no hay resultados públicos de este repositorio que permitan confrontarlos de forma rigurosa, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias
- El modelo no acepta lenguaje natural libre: espera un formato concreto de lista de controles etiquetados con letras y responde con una letra. Debe respetarse el protocolo que ilustra hand.py.
- Idiomas: solo ingles declarado; no se garantiza el comportamiento con interfaces en castellano u otros idiomas.
- Longitud de contexto no publicada; no se puede asumir una ventana amplia para historiales largos de interaccion.
- Los datos de rendimiento (652/700) proceden de la prueba del propio autor sobre pasos individuales, no de un benchmark independiente auditado.
- Riesgo de alucinacion: al elegir entre controles enumerados, el modelo puede seleccionar una letra existente pero incorrecta; conviene validar acciones destructivas.
- Repositorio muy reciente (diciembre de 2026) y sin descargas ni likes registrados; madurez de la comunidad y soporte no verificables.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base xyrod6/Sleight-2B y la dependencia de llama.cpp.
- hand.py no carga archivos GGUF por si mismo segun la model card, por lo que la integracion requiere trabajo adicional.

## Enlaces
- Repositorio GGUF: https://huggingface.co/xyrod6/Sleight-2B-GGUF
- Modelo base Sleight-2B: https://huggingface.co/xyrod6/Sleight-2B
- Version MLX 6 bits: https://huggingface.co/xyrod6/Sleight-2B-MLX-6bit
- Script hand.py: https://huggingface.co/xyrod6/Sleight-2B/blob/main/hand.py
- Pesos Q8_0: https://huggingface.co/xyrod6/Sleight-2B-GGUF/resolve/main/Sleight-2B-Q8_0.gguf
- Pesos Q4_K_M: https://huggingface.co/xyrod6/Sleight-2B-GGUF/resolve/main/Sleight-2B-Q4_K_M.gguf
- Proyector mmproj F16: https://huggingface.co/xyrod6/Sleight-2B-GGUF/resolve/main/mmproj-Sleight-2B-f16.gguf
