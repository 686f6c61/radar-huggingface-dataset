# sdivyanshu90/counterproof-gpt-oss-adapter

## Resumen

CounterProof Halo adapter es un adaptador LoRA de rango 8 entrenado mediante Supervised Fine-Tuning (SFT) sobre el modelo base openai/gpt-oss-20b. Lo desarrolla el usuario sdivyanshu90 y su proposito es muy concreto: verificar si una transicion de factura ya ejecutada refuta una cota expresada en lenguaje natural sobre disminuciones de precio. No se trata de un modelo generalista, sino de un componente especializado en verificacion de certificados dentro del proyecto CounterProof.

El adaptador no realiza descubrimiento abierto de testigos (open-ended witness discovery); se limita a comprobar certificados cuando ya se le proporcionan la transicion ejecutable y la disminucion de precio asociada. El entrenamiento se llevo a cabo durante 256 pasos sobre el commit 6cee5e81ee83917806bbde320786a8fb61efebee del modelo base, y tanto la gramatica como el rango de precios empleados son sinteticos.

Por su naturaleza, es un artefacto de investigacion experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara pipeline ni idiomas soportados, y su utilidad practica esta acotada al dominio de verificacion formal de restricciones sobre transiciones de facturacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer openai/gpt-oss-20b |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base gpt-oss-20b tiene 20.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) con rango 8, implementada mediante la libreria PEFT, aplicada sobre el modelo openai/gpt-oss-20b fijado en el commit 6cee5e81ee83917806bbde320786a8fb61efebee. El entrenamiento consistio en 256 pasos de Supervised Fine-Tuning (SFT) bajo la denominacion "Halo SFT". No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La tarea de entrenamiento es la verificacion de certificados: dado un enunciado en lenguaje natural que impone una cota sobre disminuciones de precio, junto con una transicion de factura ya ejecutada y su disminucion de precio concreta, el modelo debe determinar si dicha transicion refuta la cota. Tanto la gramatica de las transiciones como el rango de precios son sinteticos, lo que sugiere un entorno controlado de evaluacion mas que un corpus de produccion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Verificacion de certificados: determina si una transicion de factura ejecutada refuta una cota en lenguaje natural sobre disminuciones de precio.
- Razonamiento acotado sobre transiciones ejecutables con precios sinteticos.
- Hereda las capacidades del modelo base gpt-oss-20b en la medida en que el adaptador LoRA no las degrade, aunque la model card no lo detalla.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador esta disenado para una unica tarea de verificacion.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de restricciones de precios en facturacion: el adaptador recibe una transicion ejecutada y una cota expresada en lenguaje natural, y devuelve si la transicion la refuta; encaja en pipelines de validacion automatizada de reglas comerciales.
- Auditoria de descuentos: permite comprobar de forma automatizada si una secuencia de ajustes de precio respeta los limites pactados en contratos redactados en lenguaje natural.
- Pruebas de sistemas de facturacion: se puede integrar como oraculo de verificacion en suites de test que generan transiciones sinteticas y comprueban invariantes de precio.
- Investigacion en verificacion formal asistida por LLM: sirve como punto de partida para experimentos sobre certificados y cotas en dominios sinteticos.
- Deteccion de anomalias en secuencias de facturas: al verificar cotas sobre disminuciones de precio, puede senalar transiciones que las vulneran en entornos controlados.
- Prototipado de asistentes de cumplimiento normativo: util para demostrar como un LLM con adaptador especializado puede razonar sobre reglas numericas expresadas en texto, siempre dentro del dominio sintetico entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargar el modelo base gpt-oss-20b en precision completa se requieren del orden de 40 GB, reducibles con cuantizacion, pero la model card no aporta cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion empleada, no documentada.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargar el modelo base openai/gpt-oss-20b y aplicar el adaptador mediante la libreria PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| counterproof-gpt-oss-adapter | LoRA rango 8 sobre 20B | no disponible | Verificacion de certificados de precio | Apache 2.0 | Hugging Face (0 descargas) |
| openai/gpt-oss-20b | 20B | no disponible en esta ficha | Proposito general | no disponible en esta ficha | Hugging Face |
| Alternativas especializadas en verificacion formal | no disponible | no disponible | Verificacion de restricciones | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: solo verifica certificados; no realiza descubrimiento abierto de testigos ni razonamiento general.
- Datos sinteticos: la gramatica y el rango de precios del entrenamiento son sinteticos, por lo que la transferencia a datos reales de facturacion no esta garantizada.
- Sin metricas publicadas: no hay benchmarks ni evaluaciones que respalden su fiabilidad.
- Sin adopcion: 0 descargas y 0 likes indican que es un artefacto experimental sin validacion externa.
- Idiomas no declarados: se desconoce el comportamiento multilingue.
- Riesgo de alucinacion: inherente al modelo base; en tareas de verificacion, una respuesta erronea podria aceptar o rechazar certificados de forma incorrecta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b puede tener condiciones propias que deben revisarse antes de produccion.
- Requiere el modelo base: el adaptador no es autonomo y necesita cargar openai/gpt-oss-20b en el commit indicado.

## Enlaces

- [Adaptador en Hugging Face](https://huggingface.co/sdivyanshu90/counterproof-gpt-oss-adapter)
- [Modelo base openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [Writeup publico del proyecto](https://huggingface.co/spaces/sdivyanshu90/counterproof-gpt-oss-halo)
