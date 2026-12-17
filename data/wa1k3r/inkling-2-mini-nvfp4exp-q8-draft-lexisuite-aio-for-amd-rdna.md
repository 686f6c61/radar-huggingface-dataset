# Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA

## Resumen

Inkling-2-Mini with LexiSuite, all in one es una imagen de arranque USB publicada por Wa1k3r que contiene una distribucion completa de LexiSuite Developer (version `d85535a`) con el modelo Inkling-2-Mini ya cuantizado y empaquetado en formato GGUF. El modelo base es Inkling-2-Mini, de Thinking Machines Lab, una arquitectura de mezcla de expertos (MoE) bajo licencia Apache 2.0, y el archivo incluido es la cuantizacion Inkling-2-Mini 8Q RCO-GPTQ con la cabeza de borrador (draft head) del propio modelo empaquetada dentro.

El objetivo del repositorio no es distribuir un modelo aislado, sino ofrecer una experiencia de inferencia local llave en mano sobre GPU AMD RDNA3: se escribe la imagen en un pendrive de 32 GB o mas, se arranca el equipo desde el, se abre la direccion que aparece en pantalla y el modelo ya esta en la carpeta de modelos del panel de control, sin descarga ni configuracion de motor. Incluye LexiOS sobre Linux 7.4-rc6, LexiKernel, el motor de inferencia LexiEngine, el panel LexiPanel y el agente LexiAgent, todo escrito en Rust, ademas de un kit de desarrollo Rust offline en la particion de datos.

La relevancia actual radica en que demuestra un flujo completo de LLM local sobre hardware de consumo AMD (probado en una RX 7900 XTX de 24 GB con contexto de 65.536 tokens y 20,6 GB de memoria de tarjeta en uso tras la carga), con cuantizacion mixta NVFP4 para expertos y Q8_0 con redondeo calibrado GPTQ para las matrices de atencion. El repositorio acumula 13.964 descargas y un tamano total de 170,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Inkling-2-Mini; cuantizacion mixta NVFP4 + Q8_0 (GPTQ) |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (contexto probado en la imagen; prompts de hasta 55.096 tokens respondidos) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits float, copiados bit a bit del checkpoint); matrices de atencion en Q8_0 con redondeo calibrado GPTQ; resto en Q8_0 o tal como se publico |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 para el modelo Inkling-2-Mini y el archivo cuantizado; LexiSuite gratuito para uso privado, investigacion y educativo, uso comercial a 100 USD por instancia y ano |
| Formato de pesos | GGUF (`Inkling-2-Mini-8Q-RCO-GPTQ.gguf`, 18,3 GB, SHA-256 `e2033b2d8b54335f22c1cbe3bbb4cfa5da642c70750443958ef4d65e064b37fa`) empaquetado dentro de una imagen de disco arrancable `.img.xz` (19,2 GB comprimida, 27,1 GB escrita) |

## Arquitectura y entrenamiento

El modelo subyacente, Inkling-2-Mini de Thinking Machines Lab, es una arquitectura de mezcla de expertos segun las etiquetas del repositorio (`mixture-of-experts`). La informacion disponible no detalla el numero de capas, dimensiones ocultas, numero de expertos ni regimen de enrutamiento, ni el volumen o composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de atencion o decodificacion especulativa en el modelo base.

La innovacion destacable de esta publicacion es el esquema de cuantizacion y el empaquetado: los expertos conservan el formato de 4 bits float del vendedor (NVFP4) copiado bit a bit del checkpoint original, mientras que las matrices de atencion se cuantizan a 8 bits (Q8_0) con redondeo calibrado GPTQ, y el resto de tensores queda en Q8_0 o en su precision publicada. La cabeza de borrador (draft head) del propio modelo se incluye dentro del archivo GGUF, lo que habilita decodificacion especulativa en el motor LexiEngine sin ficheros adicionales. El archivo resultante ocupa 18,3 GB y es identico byte a byte al publicado en el repositorio Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ.

## Capacidades

- Generacion de texto en ingles con contexto largo: la imagen fue probada con 65.536 tokens de ventana y respondio a prompts de hasta 55.096 tokens.
- Inferencia local sobre GPU AMD RDNA3 mediante el motor LexiEngine (Rust) y la API Vulkan, con el binario incluido en la propia imagen.
- Decodificacion especulativa mediante la draft head empaquetada en el GGUF.
- Agente LexiAgent con modo de enjambre: un agente lider reparte una tarea entre agentes trabajadores sobre el mismo motor.
- Funciones Knowledge y Tables: el agente busca en documentos del usuario y calcula respuestas exactas a partir de tablas de datos.
- Funciones Fit y abliteration desde un modelo de cualquier precision, segun las notas de version de LexiSuite `d85535a`.
- Panel de control web LexiPanel accesible desde cualquier navegador de la red local, con gestion de instancias del modelo.
- Kit de desarrollo Rust offline en la particion de datos: toolchain Rust 1.100.1, almacen de crates y herramientas `lexi-dev`, de modo que el codigo compila sin red.
- Arranque con Secure Boot mediante el certificado de desarrollo de LexiSuite (o con Secure Boot desactivado).
- No se documentan capacidades de vision, audio, tool calling generico ni function calling fuera del ecosistema LexiSuite.

## Casos de uso

- Inferencia local llave en mano en un equipo de desarrollo: escribir la imagen en un pendrive de 32 GB o mas, arrancar desde el y abrir la direccion del panel permite tener el modelo sirviendo texto en minutos, sin descargas ni instalacion de dependencias, lo que resulta adecuado para entornos con red restringida o para pruebas repetibles sobre hardware AMD.
- Desarrollo Rust sin conexion: la particion de datos incluye el toolchain Rust 1.100.1, un almacen de crates y `lexi-dev`, por lo que se pueden compilar proyectos y extensiones del motor en una maquina aislada de la red.
- Procesamiento de documentos largos en ingles: con 65.536 tokens de contexto y prompts de hasta 55.096 tokens validados, el modelo sirve para resumir, extraer y responder preguntas sobre contratos, informes tecnicos o documentacion extensa en una sola pasada.
- Automatizacion de busqueda documental y calculo sobre tablas: las funciones Knowledge y Tables del agente permiten consultar los documentos del usuario y obtener respuestas exactas a partir de tablas de datos, util para analisis interno sin enviar informacion a la nube.
- Orquestacion de tareas con agentes: el modo de enjambre reparte una tarea entre agentes trabajadores sobre el mismo motor, adecuado para descomponer flujos de analisis o generacion en subtareas paralelas en una estacion de trabajo.
- Evaluacion de cuantizacion mixta NVFP4 + Q8_0 GPTQ: el archivo GGUF de 18,3 GB y las mediciones publicadas en su pagina permiten comparar calidad y consumo de memoria frente a otras cuantizaciones del mismo modelo base en una RX 7900 XTX.
- Entorno de investigacion reproducible: la imagen fija versiones (LexiSuite `d85535a`, Linux 7.4-rc6, kernel LexiKernel, motor y modelo con SHA-256 verificables) y pasa nueve comprobaciones de arranque en maquina virtual, lo que facilita repetir experimentos sobre el mismo binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones recogidas son de caracter operativo: en una RX 7900 XTX (24 GB), con el binario del motor incluido en la imagen y el mismo archivo de modelo, el servicio se levanto con contexto de 65.536 tokens consumiendo 20,6 GB de memoria de tarjeta tras la carga; se respondieron 3 de 3 preguntas de texto y se atendieron prompts de hasta 55.096 tokens. El autor indica que son compilaciones de desarrollo, no versiones cualificadas para produccion.

## Requisitos de hardware

- VRAM estimada: 20,6 GB de memoria de tarjeta en uso tras la carga con contexto de 65.536 tokens, medido en una RX 7900 XTX de 24 GB. El archivo GGUF pesa 18,3 GB, por lo que el margen sobre 24 GB es estrecho al usar el contexto maximo.
- GPU recomendadas: AMD Radeon RX 7900 XTX (24 GB, RDNA3) es la unica tarjeta documentada como probada. El repositorio esta etiquetado para `radeon`, `rdna3`, `vulkan` y `rx-7900-xtx`.
- GPU de consumo: si cabe en una GPU de consumo de 24 GB como la RX 7900 XTX; no hay datos de funcionamiento en tarjetas con menos VRAM ni en GPU NVIDIA.
- Opciones de despliegue: la imagen incluye LexiEngine (motor propio en Rust sobre Vulkan) y LexiPanel como panel de control; el archivo GGUF es compatible con el ecosistema GGUF, aunque no se documenta su uso con llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Almacenamiento: pendrive de 32 GB o mas (la imagen escrita ocupa 27,1 GB; la descarga comprimida, 19,2 GB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos de la misma categoria ni mediciones comparativas; el unico punto de referencia es el propio modelo base sin cuantizar (thinkingmachines/Inkling-2-Mini), del que no se ofrecen especificaciones numericas en esta ficha.

## Limitaciones y advertencias

- Solo ingles: el campo `language` del repositorio declara unicamente `en`, por lo que no hay soporte multilingue documentado.
- Compilacion de desarrollo: el autor indica explicitamente que son builds de desarrollo y no versiones cualificadas para produccion; las pruebas de arranque se limitaron a nueve comprobaciones en maquina virtual.
- Cobertura de pruebas muy reducida: la validacion del modelo en GPU se resume en 3 de 3 preguntas de texto respondidas y prompts de hasta 55.096 tokens, sin benchmarks de calidad, codigo o matematicas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para esta cuantizacion; el redondeo GPTQ en las matrices de atencion puede degradar la precision respecto al checkpoint original, aunque no se cuantifica.
- Restriccion de licencia en el software: aunque el modelo es Apache 2.0, LexiSuite es gratuito solo para uso privado, investigacion y educativo; el uso comercial cuesta 100 USD por instancia y ano. Un despliegue comercial de la imagen completa requiere esa licencia.
- Secure Boot: la imagen esta firmada con el certificado de desarrollo de LexiSuite; si el firmware no lo tiene en la lista de permitidos hay que anadirlo una vez o arrancar con Secure Boot desactivado.
- Requisitos de memoria ajustados: con 20,6 GB en uso sobre 24 GB de VRAM al contexto maximo, no queda margen para contextos mayores ni para cargas concurrentes en la misma tarjeta.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- Dependencia de un ecosistema propietario: el flujo de uso, el motor y el agente son especificos de LexiSuite (Rust, Vulkan, RDNA3), sin documentacion de integracion con stacks estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA
- Modelo cuantizado de referencia: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de inicio de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
- Documentacion de Secure Boot: https://lexipanel.com/docs/Secure-Boot.html
- Licencia de LexiSuite: https://lexipanel.com/docs/License.html
- Notas de version de LexiSuite: https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
