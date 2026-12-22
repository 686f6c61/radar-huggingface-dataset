# speed-brain-ai/functora

## Resumen

Functora (publicado bajo el identificador `speed-brain-ai/functora`) es, segun la model card, una aplicacion de escritorio gratuita para Windows desarrollada por speedbrain que sirve como herramienta de planificacion de soluciones IT sobre Azure. No se trata de un modelo de lenguaje en sentido estricto: el repositorio de Hugging Face aloja la model card, una demo web en Spaces y, segun el autor, el "search model" asociado a la aplicacion. El tamano del repositorio es de 0.0 GB, lo que sugiere que no contiene pesos de un modelo de gran tamano.

La herramienta propone un modelo unico de la solucion que se representa en tres niveles enlazados (arquitectura arc42, mapa logico con contenedores y conexiones, y nivel tecnico con un flujo de trabajo por caso de uso), con notaciones ArchiMate o C4 y un mapa de Azure. Ademas, permite simular trafico y rutas de ataque, generar infraestructura como codigo en Bicep y ejecutar simulaciones de pedidos de cliente (instancias GPU, chatbots con datos corporativos, entrenamiento ML con puertas de calidad).

Es relevante ahora como ejemplo de herramienta de arquitectura asistida por IA que delega las capacidades generativas en modelos de terceros (Anthropic, OpenAI o Azure OpenAI) y utiliza un modelo local de busqueda semantica (una copia de BAAI/bge-m3 en ONNX int8). No se dispone de datos sobre arquitectura, parametros ni contexto del propio "functora", por lo que las especificaciones tecnicas se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo de busqueda asociado usa ONNX int8) |
| Idiomas soportados | en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del componente denominado "functora" en la model card proporcionada. El autor describe la aplicacion como un cliente de escritorio Electron para Windows (el binario distribuido es `Functora-3.0.0-win-x64.zip`, portable y sin instalacion) que se comunica con modelos externos de Anthropic, OpenAI o Azure OpenAI para las funciones de asistente ("AI desk", agente de proyecto, consultor de arquitectura y juez de simulacion).

La busqueda semantica multilingue se resuelve localmente mediante una copia de BAAI/bge-m3 en formato ONNX con cuantizacion int8, publicada en el repositorio `speed-brain-ai/bge-m3-onnx` bajo licencia MIT. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO) para ningun componente.

## Capacidades

- Planificacion de arquitecturas IT sobre Azure con tres niveles enlazados: arc42, mapa logico y nivel tecnico.
- Representacion en notaciones ArchiMate o C4 y mapa de recursos de Azure.
- Simulacion de seguridad: trafico, rutas de ataque, animacion de brechas, hallazgos con correccion en un clic y modo caos (error humano).
- Simulaciones de pedidos de cliente: instancia GPU del catalogo de servicios, chatbot con datos corporativos y entrenamiento ML con puertas de calidad.
- "AI desk" con recepcion que deriva al guia de la aplicacion, agente de proyecto, consultor de arquitectura o juez de simulacion, usando Anthropic, OpenAI o Azure OpenAI (Entra ID, sin almacenar clave).
- Vista "Organize" que ordena el mapa en un flujo logico de izquierda a derecha y reduce conexiones cruzadas.
- Generacion de infraestructura como codigo en Bicep (deployment stacks) a partir del mapa, simulada o ejecutada con Azure CLI, con comprobacion de conexion a Azure.
- Gestion de proyectos: KPIs, stakeholders, ADRs, casos de uso, pestanas, repositorios Git y GitHub, exportacion a PowerPoint, mapa mental e infografia.
- Interfaz en ingles y aleman, con cuatro temas.
- Busqueda semantica multilingue local mediante BAAI/bge-m3 (ONNX int8).

## Casos de uso

- Documentacion de arquitectura arc42: el equipo modela la solucion en el nivel arc42 con capitulos obligatorios y la herramienta mantiene coherencia con el mapa logico y el nivel tecnico, evitando documentacion desactualizada.
- Revision de seguridad de disenos Azure: se ejecuta la simulacion de trafico y rutas de ataque sobre el mapa para detectar brechas antes del despliegue, con hallazgos y correcciones sugeridas en un clic.
- Generacion de Bicep desde el diseno: el mapa de recursos se traduce en deployment stacks de Bicep que pueden simularse o ejecutarse con Azure CLI, reduciendo el trabajo manual de infraestructura como codigo.
- Formacion y simulacion de incidentes: el modo caos introduce errores humanos en la simulacion para entrenar al equipo en respuesta a fallos.
- Estimacion de costes y capacidad para cargas GPU: la simulacion de pedidos de cliente con instancias GPU del catalogo de servicios permite validar requisitos antes de aprovisionar.
- Validacion de chatbots corporativos: la simulacion de un chatbot con datos de la empresa ayuda a comprobar el diseno de la solucion de IA generativa antes de construirla.
- Gestion de proyectos y comunicacion: exportacion a PowerPoint, mapa mental e infografia para presentar la arquitectura a stakeholders, junto con KPIs y ADRs.
- Asistencia con modelos externos: el AI desk integra Anthropic, OpenAI o Azure OpenAI para responder preguntas sobre el proyecto, siempre que el usuario aporte su propia clave o despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Aplicacion de escritorio para Windows x64 distribuida como zip portable (`Functora-3.0.0-win-x64.zip`), sin instalacion.
- Compilacion desde codigo fuente requiere Git y Node.js 22.12 o superior (`npm ci`, `npm start` o `npm run dist`).
- El binario no esta firmado con codigo, por lo que Windows SmartScreen muestra un aviso en el primer arranque.
- La busqueda semantica local usa BAAI/bge-m3 en ONNX int8, lo que reduce los requisitos de memoria frente al modelo original.
- Las funciones de IA generativa dependen de servicios externos (Anthropic, OpenAI o Azure OpenAI), por lo que requieren conectividad y credenciales del usuario.
- No se dispone de datos de VRAM, GPU recomendadas, latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no describe un modelo de lenguaje comparable con alternativas de la misma categoria; se trata de una aplicacion de planificacion de arquitectura Azure con componentes de IA delegados en terceros.

## Limitaciones y advertencias

- No es un modelo de lenguaje: el repositorio no contiene pesos (0.0 GB) y las capacidades generativas dependen de proveedores externos.
- El binario de Windows no esta firmado, lo que obliga a saltar el aviso de SmartScreen o a compilar desde el codigo fuente.
- Las funciones de IA requieren claves o despliegues propios de Anthropic, OpenAI o Azure OpenAI; sin ellos, la asistencia generativa no esta disponible.
- La interfaz solo esta en ingles y aleman.
- La demo web en Hugging Face Spaces solo permite simulaciones.
- La licencia Apache 2.0 cubre la aplicacion, pero los componentes y modelos de terceros mantienen sus propias licencias (NOTICE y THIRD_PARTY_LICENSES.md dentro del zip).
- No se han publicado benchmarks ni evaluaciones de calidad de las simulaciones o de las sugerencias de arquitectura.
- El proyecto es de version 3.0.0 y su madurez en produccion no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/speed-brain-ai/functora
- Demo web (Hugging Face Spaces): https://huggingface.co/spaces/speed-brain-ai/functora
- Repositorio GitHub: https://github.com/speed-brain-ai/functora
- Release v3.0.0: https://github.com/speed-brain-ai/functora/releases/tag/v3.0.0
- Descarga directa: https://github.com/speed-brain-ai/functora/releases/download/v3.0.0/Functora-3.0.0-win-x64.zip
- Ultima release: https://github.com/speed-brain-ai/functora/releases/latest
- Sitio web: https://speedbrain.ai
- Modelo de busqueda asociado: https://huggingface.co/speed-brain-ai/bge-m3-onnx
