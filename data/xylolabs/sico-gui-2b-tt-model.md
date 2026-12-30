# Xylolabs/Sico-GUI-2B-tt-model

## Resumen
Sico-GUI-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-2B sobre aceleradores Tenstorrent Blackhole. Incluye scripts, manifiesto e instrucciones para cargar los pesos cuantizados en bfp8 y levantar un servidor HTTP compatible con la API de OpenAI mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El modelo subyacente es una variante de 2.000 millones de parametros derivada de la familia Qwen3, orientada a generacion de texto y con soporte de llamadas a herramientas. Su interes practico radica en ofrecer una alternativa de inferencia en hardware Blackhole (chips P150, configuraciones p300 y p300x2) con metricas publicadas de latencia, throughput y energia por token, algo poco frecuente fuera de GPU.

La relevancia actual es doble: por un lado, amplia el catalogo de modelos ejecutables en Tenstorrent con un flujo reproducible (pull, serve, check); por otro, documenta rendimiento energetico concreto (0,571 J/token en un solo chip) que interesa a equipos que evaluan coste por inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (base microsoft/Sico-GUI-2B) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor desplegado) |
| Tipos de cuantizacion | bfp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos heredados de microsoft/Sico-GUI-2B); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8/ (4,45 GB), cargados desde Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen3 y se presenta como finetune de microsoft/Sico-GUI-2B con 2.000 millones de parametros, 4.224 tokens de ventana efectiva en el despliegue y soporte de function calling. No se proporciona informacion sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de la arquitectura mas alla de la identificacion como familia Qwen3.

El aporte tecnico de esta publicacion esta en el stack de ejecucion: los pesos se almacenan en bfp8 (formato de 8 bits con exponente compartido, propio de TENSTORRENT/Tensix) y se ejecutan con tensix-runner y tensix-kernels sobre ttnn 0.83.0. El servidor expone un endpoint compatible con OpenAI con max_num_seqs = 1 y compila kernels TT-NN por longitud de prompt en un directorio .tt-cache en el primer arranque. No se documenta decodificacion especulativa ni atencion lineal.

## Capacidades
- Generacion de texto con ventana de hasta 4.224 tokens.
- Soporte de tool calling / function calling, verificable con el comando tt-model check --tools; el changelog indica que las llamadas a herramientas conservan los tipos de argumento.
- Soporte de streaming, con correccion en el último release para devolver listas y ocultar cadenas de parada.
- Integracion con el flujo tt-model-manager de Tenstorrent para descarga, arranque y comprobaciones.
- Modelo declarado como text-generation: modelo de texto, entrada y salida de texto.
- No se documentan capacidades de vision, audio, modo think explicito ni razonamiento multi-paso nativo.

## Casos de uso
- Asistencia en automatizacion de interfaz grafica: el modelo base Sico-GUI-2B esta enfocado a tareas de GUI, por lo que puede generar y validar instrucciones estructuradas como parte de un agente de automatizacion; el despliegue text-in/text-out permite integrarlo como backend en un pipeline de acciones.
- Llamadas a herramientas en backends internos: con function calling activado, el servidor puede actuar como motor de seleccion de herramientas en flujos de orquestacion (por ejemplo, consultas a bases de datos o APIs internas) con max_num_seqs = 1 para cargas de baja concurrencia.
- Evaluacion de hardware Blackhole: el paquete permite medir TTFT, throughput (pp y tg), potencia y J/token sobre P150, p300 y p300x2, lo que sirve para decidir configuraciones de despliegue en entornos con restricciones termicas o de consumo.
- Despliegue en entornos de baja potencia: con 63 W medidos en un chip P150 y 0,571 J/token, es util para prototipos en equipos con presupuesto energetico reducido (QuietBox 2, 4x Blackhole p300c, 180 W TDP).
- Pruebas reproducibles de cuantizacion bfp8: el paquete fija commits en install.sh y versiona ttnn 0.83.0, lo que permite reproducir exactamente la configuracion de inferencia para estudios comparativos de precision (KL divergence y answer-check accuracy publicados en el repositorio de pesos).
- Integracion con herramientas compatibles con OpenAI: al exponer un servidor HTTP con esa interfaz, puede conectarse a clientes y SDKs existentes sin cambiar el codigo de la aplicacion cliente, util como sustituto local en pruebas de integracion.

## Benchmarks y rendimiento
Rendimiento medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), ISL 512, OSL 128, 1 usuario:

| Perfil | Chips | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 78,9 | 6.493,2 | 102,71 | 63,0 | 0,571 | d4096: 101,59 |
| p300 | 2 | 78,1 | 6.554,4 | 136,80 | 111,3 | 0,716 | d4096: 133,25 |
| p300x2 | 4 | 62,0 | 8.253,0 | 205,54 | 200,6 | 0,922 | d4096: 197,03 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix para datos de KL divergence y answer-check accuracy.

## Requisitos de hardware
- Hardware objetivo: Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips); el entorno de medida es QuietBox 2 con 4x Blackhole p300c a 180 W TDP.
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0; el script install.sh instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Peso de los pesos: 4,45 GB en formato bfp8.
- Se recomienda clonar preferentemente el repositorio o descargar con tt-model pull Xylolabs/Sico-GUI-2B-tt-model --with-weights.
- No hay opcion de despliegue en GPU consumer (RTX 4090, etc.) documentada: es un paquete especifico para Tenstorrent Blackhole.
- Latencia y throughput por perfil: TTFT entre 62,0 y 78,9 ms; generacion de 102,71 a 205,54 tokens/s segun numero de chips; consumo de 63,0 a 200,6 W y coste de 0,571 a 0,922 J/token.
- Servidor: single-request (max_num_seqs = 1), lo que limita el despliegue en escenarios con concurrencia alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento documentado |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-tt-model | 2B | 4.224 tokens | MIT (pesos) / Apache-2.0 (scripts) | Tenstorrent Blackhole, servidor OpenAI-compatible | Hasta 205,54 tok/s en 4 chips; no disponible frente a benchmarks estandar |
| microsoft/Sico-GUI-2B (base) | no disponible | no disponible | MIT | GPU/CPU segun ecosistema Hugging Face | no disponible |
| Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix (repositorio de pesos) | 2B | no disponible | MIT | Carga de pesos bfp8 para Blackhole | Publica KL divergence y answer-check accuracy |

No se dispone de comparativas cuantitativas frente a otros modelos de 2B en la informacion proporcionada.

## Limitaciones y advertencias
- El despliegue esta restringido a hardware Tenstorrent Blackhole (P150, p300, p300x2) y a Linux x86_64; no es portable a GPU sin un nuevo empaquetado.
- El servidor es single-request (max_num_seqs = 1) y limita el contexto a 4.224 tokens: no apto para cargas concurrentes o contextos largos.
- La primera ejecucion compila kernels TT-NN por longitud de prompt, lo que anade latencia inicial de arranque.
- No se han publicado benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; no hay datos que permitan estimar fiabilidad frente a alucinaciones.
- No se especifican idiomas soportados ni sesgos conocidos.
- Los pesos siguen la licencia MIT del modelo base, pero los scripts del bundle son Apache-2.0; conviene revisar ambos ficheros (LICENSE y LICENSE-MODEL) antes de redistribuir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa compania.
- El bundle fija commits concretos en install.sh y ttnn 0.83.0; actualizaciones del entorno pueden romper la reproducibilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/Sico-GUI-2B-Tenstorrent-Tensix
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
