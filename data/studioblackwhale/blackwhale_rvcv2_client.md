# StudioBlackwhale/Blackwhale_RVCv2_Client

## Resumen

Blackwhale RVCv2 Client 3.1.3 es la distribucion cliente de escritorio de Studio Blackwhale para el motor de conversion de voz RVC v2. No es un modelo de lenguaje: el repositorio de Hugging Face (20,8 GB) aloja un instalador ejecutable de Windows de 3,92 GB, runtimes empaquetados, modelos de voz y material grafico, no pesos de un modelo transformador en formato abierto.

El objetivo de la herramienta es la conversion de voz en local (voice-to-voice) sobre Windows, con dos caminos de ejecucion: CUDA para GPU NVIDIA y DirectML en fase beta para otros aceleradores compatibles con la API de DirectML. El motor de conversion es identico al de la version 3.1.2; los cambios de 3.1.3 son de licenciamiento y aviso legal.

La relevancia para desarrolladores e investigadores es acotada: el codigo cliente de Studio Blackwhale se publica bajo licencia MIT, mientras que el instalador, los modelos de voz, los runtimes incluidos y los componentes de terceros quedan sujetos a sus propios terminos. El repositorio no documenta parametros, contexto ni arquitectura interna, por lo que los datos tecnicos disponibles se limitan a la distribucion binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de conversion de voz RVC v2 (no se especifica la arquitectura interna del modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | blackwhale-mit-code-and-component-licenses (codigo cliente bajo MIT; instalador, modelos de voz, runtimes y terceros con condiciones propias) |
| Formato de pesos | no disponible (el repositorio distribuye un instalador .exe de 3,92 GB junto a runtimes y modelos de voz) |

## Arquitectura y entrenamiento

El repositorio corresponde a un cliente de escritorio, no a una publicacion de investigacion de un modelo. La model card declara explicitamente que el motor de conversion de voz es el mismo que en la version 3.1.2 y que el instalador unico incluye tanto CUDA como DirectML (beta). No se detalla la arquitectura de la red de conversion de voz, el tamano de los modelos de voz incluidos, los datos de entrenamiento, su composicion ni si hubo etapas de ajuste supervisado o refuerzo.

Lo unico que se define con precision es el reparto de licencias y el empaquetado: el codigo cliente propio de Studio Blackwhale pasa a MIT en 3.1.3, mientras que el arte, los modelos de voz, los runtimes integrados y los componentes de terceros conservan sus condiciones particulares, recogidas en el archivo COPYRIGHT-NOTICE.txt. El instalador es autocertificado por Studio Blackwhale, por lo que Windows puede mostrar un aviso de editor desconocido, y se exigen 11,3 GB de espacio libre para la instalacion.

## Capacidades

- Conversion de voz (voice conversion) en local sobre Windows, con el motor RVC v2.
- Inferencia acelerada por CUDA en GPU NVIDIA y alternativa DirectML en fase beta.
- Ejecucion como aplicacion de escritorio autocontenida con runtimes empaquetados.
- Uso de modelos de voz suministrados en el propio paquete.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues; la model card solo aparece en ingles y coreano.
- No se documenta modo think ni etiquetas think.

## Casos de uso

- Doblaje y postproduccion de voz en local: el cliente convierte una pista de voz grabada hacia el timbre de un modelo de voz incluido, con el incentivo de que todo el procesado ocurre en la maquina del usuario y no exige subir audio a terceros.
- Prototipado de pipelines de audio en Windows: al exponerse el codigo cliente bajo MIT, un equipo puede integrar el cliente en sus propios flujos y adaptar la interfaz, manteniendo combustible separado para los modelos de voz.
- Documentacion y evaluacion de terceros: el repositorio sirve como referencia de como se empaqueta un cliente RVC v2 con CUDA y DirectML en un unico instalador, util para auditores de licencias.
- Analisis de cumplimiento: el desglose entre codigo MIT, modelos de voz, runtimes y terceros permitir revisar que componente impone que obligacion antes de desplegar.
- Estaciones de trabajo sin GPU NVIDIA: la variante DirectML (beta) permite probar el motor sobre hardware compatible con DirectML en Windows, con la advertencia de que es beta.
- Reproduccion de entornos de escritorio: el hash SHA-256 publicado para 3.1.3 y las versiones anteriores descargables facilitan fijar una version concreta en un entorno controlado.
- Pruebas de conversion con GPU NVIDIA dedicada: la rama CUDA es la ruta estable para ejecutar el motor con mayor rendimiento respecto a la variante beta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de conversion, latencia ni throughput, ni tampoco comparativas con otros sistemas de conversion de voz.

## Requisitos de hardware

- Sistema operativo: Windows, segun la distribucion del instalador .exe.
- Espacio en disco: 11,3 GB libres requeridos para la instalacion segun la model card.
- GPU: el paquete incluye CUDA y DirectML (beta); no se especifican modelos de GPU ni minimos de VRAM.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no se detalla, aunque la inclusion de DirectML (beta) apunta a hardware no NVIDIA compatible con esa API.
- Opciones de despliegue: aplicacion de escritorio Windows con instalador propio; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un cliente de conversion de voz.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blackwhale RVCv2 Client 3.1.3 | Cliente de escritorio para conversion de voz RVC v2 | no disponible | no disponible | MIT para el codigo cliente; modelos de voz, runtimes y terceros con condiciones propias | Instalador Windows en Hugging Face (3,92 GB) y codigo en GitHub |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada alternativas comparables con datos verificables.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje y no debe evaluarse con criterios de LLM: no hay parametros, contexto, idiomas ni benchmarks declarados.
- El instalador esta autocertificado por Studio Blackwhale y Windows puede mostrar un aviso de editor; la model card menciona este hecho y tambien confirma que el paquete no ha sido firmado por una autoridad de certificacion externa.
- Solo se distribuye para Windows; no hay paquetes para Linux o macOS.
- La variante DirectML se etiqueta como beta y no se detalla su cobertura de hardware.
- El codigo cliente es MIT, pero los modelos de voz, el arte, los runtimes y los componentes de terceros tienen sus propias condiciones: la licencia MIT no cubre todo el contenido del repositorio. Es imprescindible revisar COPYRIGHT-NOTICE.txt antes de cualquier uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del motor de conversion de voz en la informacion disponible; dado que se trata de sintesis de voz, existe riesgo real de uso indebido (suplantacion de identidad) que la model card no trata.
- No se publican resultados de calidad, latencia ni consumo de recursos, por lo que no es posible dimensionar un despliegue en produccion con los datos disponibles.
- El tamano del repositorio (20,8 GB) y el requisito de 11,3 GB libres indican que el cliente empaqueta runtimes pesados, lo que condiciona la distribucion en entornos de espacio limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StudioBlackwhale/Blackwhale_RVCv2_Client
- Instalador 3.1.3 (Windows, 3,92 GB): https://huggingface.co/StudioBlackwhale/Blackwhale_RVCv2_Client/resolve/main/Blackwhale-RVCv2-Client-3.1.3-Setup.exe?download=true
- Codigo fuente del cliente (MIT): https://github.com/StudioBlackwhale/blackwhale-rvc
- Licencia MIT del cliente: https://huggingface.co/StudioBlackwhale/Blackwhale_RVCv2_Client/blob/main/LICENSE
- Aviso de componentes y terceros: https://huggingface.co/StudioBlackwhale/Blackwhale_RVCv2_Client/blob/main/COPYRIGHT-NOTICE.txt
- Notas de version anteriores: https://huggingface.co/StudioBlackwhale/Blackwhale_RVCv2_Client/blob/da275c5153e81884dc49031dcaa276331eb9699e/README.md
- Aviso legal anterior: https://huggingface.co/StudioBlackwhale/Blackwhale_RVCv2_Client/blob/da275c5153e81884dc49031dcaa276331eb9699e/LICENSE
