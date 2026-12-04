# ruisv/rcdl-minifasnet

## Resumen

MiniFASNet para RK3588 es un par de modelos compilados de deteccion de vida facial (face anti-spoofing) empaquetados en formato `.rnpu` para la NPU del SoC Rockchip RK3588 y RK3588S. Los publica el autor ruisv como parte del ecosistema RCDL, una biblioteca en C++17 y Python para vision y voz en placas Rockchip. El modelo resuelve un problema concreto: dado un fotograma y una caja de cara, determinar si la cara corresponde a una persona viva o a una foto o pantalla. Se basa en los modelos upstream MiniFASNet V2 y MiniFASNet V1SE del proyecto Silent-Face-Anti-Spoofing de Minivision.

La relevancia actual reside en que son compilaciones listas para cargar en la NPU del RK3588 sin necesidad de librknnrt ni rknn-toolkit2: el propio compilador y runtime de RCDL generan y ejecutan los `.rnpu` manejando directamente el driver rknpu del kernel. Esto simplifica el despliegue en placas de borde (edge) con un consumo de espacio minimo (0,9 MB por modelo) y una latencia de decodificacion inferior al milisegundo por ejecucion.

Cada modelo recibe un recorte BGR de 80x80 pixeles en uint8 y devuelve una distribucion softmax sobre tres clases, donde la clase 1 corresponde a cara viva. La puntuacion final de vida es la media de las probabilidades de vivo de ambos modelos. La licencia es Apache-2.0 tanto en el codigo como en los pesos, aunque los terminos de los datos de entrenamiento no estan declarados por el proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniFASNet (red convolucional ligera de clasificacion de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 80x80 BGR) |
| Tipos de cuantizacion | fp16 (compilado para NPU) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos; terminos de los datos de entrenamiento no declarados) |
| Formato de pesos | `.rnpu` (formato propio de RCDL, compilado desde ONNX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MiniFASNet, una red convolucional compacta disenada para clasificacion binaria o multiclase de parches faciales en tareas de anti-spoofing. Se distribuyen dos variantes: MiniFASNet V2, que recibe la caja facial ensanchada 2,7 veces, y MiniFASNet V1SE, que la recibe ensanchada 4,0 veces. Ambas toman un recorte de 80x80 en BGR uint8 y producen un softmax de tres clases. Los pesos se compilan a fp16 para la NPU del RK3588 mediante el compilador propio de RCDL, que parte de los modelos ONNX originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que se trata de un modelo de vision y la model card no detalla el proceso de entrenamiento. La innovacion tecnica destacable es el pipeline de compilacion y ejecucion de RCDL, que evita las dependencias propietarias de Rockchip (librknnrt y rknn-toolkit2) y ejecuta los modelos directamente sobre el driver rknpu del kernel BSP. Las probabilidades por clase coinciden dentro de 0,004 con las de los modelos ONNX en coma flotante.

## Capacidades

- Clasificacion de vida facial: distingue entre cara viva, foto y pantalla a partir de un unico fotograma y una caja facial.
- Deteccion de anti-spoofing en tiempo real: 0,77 ms por ejecucion de modelo en RK3588S y 0,75 ms en RK3588.
- Puntuacion combinada: la clase viva se calcula como la media de las probabilidades de ambos modelos (V2 y V1SE).
- Entrada estandarizada: recorte BGR de 80x80 uint8, compatible con cualquier detector de caras que devuelva coordenadas (x1, y1, x2, y2) en pixeles de origen.
- Ejecucion en NPU sin librknnrt: el runtime de RCDL maneja directamente el driver rknpu.
- Integracion en Python mediante `rcdl.FaceLiveness`, `rcdl.Engine` y `rcdl.liveness_score`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de vision especializado.

## Casos de uso

- Control de acceso fisico: verificar que la persona frente a la camara es real antes de desbloquear una puerta o torniquete, usando la puntuacion de vida como condicion previa a la identificacion facial.
- Autenticacion en kioscos y cajeros: evitar que un atacante presente una foto o una pantalla para suplantar a un usuario, combinando el modelo con un detector de caras y un umbral calibrado.
- Onboarding remoto en servicios financieros: validar la prueba de vida durante la verificacion de identidad en aplicaciones moviles o terminales de borde con placa RK3588.
- Videovigilancia inteligente: filtrar fotogramas con caras falsas (fotos, pantallas, mascaras) en pipelines de analitica de video desplegados en camaras con SoC Rockchip.
- Sistemas de asistencia presencial: autenticar la presencia real de un operario en terminales industriales o de field service antes de registrar una firma o una operacion.
- Investigacion en anti-spoofing: usar los modelos como linea base ligera y reproducible en experimentos de deteccion de vida, con latencias medidas y comparables frente a las versiones ONNX.
- Prototipado en borde: desplegar un sistema completo de liveness en placas RK3588S de bajo consumo, con un coste de 1,8 MB de almacenamiento para ambos modelos y sin dependencias propietarias.

## Benchmarks y rendimiento

| Metrica | RK3588S | RK3588 |
|---|---|---|
| Ejecucion de un modelo | 0,77 ms | 0,75 ms |
| Puntuacion de una cara (ambos recortes, ambos modelos) | 2,3 ms | 2,2 ms |
| Puntuacion de vida en las dos caras de referencia | 0,57 y 0,98 | 0,57 y 0,98 |

Las mediciones se realizaron con paquetes de RCDL 0.3.0 sobre su runtime NPU, con un nucleo NPU y driver rknpu 0.9.8 (kernels BSP 6.1.118 y 6.1.141), bajo el gobernador de CPU `performance`. Cada valor es la mediana de nueve ejecuciones. Bajo el gobernador por defecto `schedutil`, las tareas que alternan NPU y CPU pueden medirse hasta cuatro veces mas lentas. Las probabilidades por clase coinciden dentro de 0,004 con los modelos ONNX en coma flotante. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en la NPU del SoC, no en GPU discreta. Cada archivo ocupa 0,9 MB.
- GPU recomendadas: no aplica; el despliegue esta pensado para la NPU integrada del Rockchip RK3588 y RK3588S.
- Cabe en consumer GPU: no aplica; el modelo esta compilado exclusivamente para la NPU Rockchip.
- Opciones de despliegue: runtime de RCDL (version 0.3.1 o superior) sobre linux-aarch64, instalable via conda desde `https://mirrors.ruis.ai/conda`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 0,75-0,77 ms por ejecucion de modelo y 2,2-2,3 ms por cara completa (ambos modelos y ambos recortes) en RK3588 y RK3588S, con gobernador `performance`.
- Requisito de driver: driver rknpu 0.9.8 de los kernels BSP de Rockchip; el driver `rocket` de kernels mainline no esta soportado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniFASNet V2/V1SE (este) | no disponible | no aplica | Apache-2.0 | Hugging Face (`.rnpu` para RK3588) |
| Silent-Face-Anti-Spoofing (ONNX upstream) | no disponible | no aplica | Apache-2.0 | GitHub de Minivision |
| Otros modelos de liveness en RK3588 | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de anti-spoofing en la informacion proporcionada. La comparacion directa mas relevante es con los modelos ONNX en coma flotante del proyecto upstream, frente a los que las probabilidades coinciden dentro de 0,004.

## Limitaciones y advertencias

- Requiere un detector de caras externo: los modelos necesitan una caja facial y no incluyen detector. RCDL no publica su build de RetinaFace porque su licencia no se ha verificado completamente.
- Sensibilidad a la caja facial: cada modelo ve la caja ensanchada 2,7x o 4,0x, por lo que una caja distinta produce un recorte distinto. En la misma foto, las cajas detectadas en placa puntuaron 0,48 y 0,94 frente a 0,57 y 0,98 con las cajas de referencia. El umbral debe calibrarse con el detector desplegado.
- Un solo fotograma, sin reto activo: el modelo juzga un unico frame y no solicita ninguna accion al usuario. Donde el spoofing sea critico, conviene combinarlo con parpadeo o giro de cabeza.
- Dependencia del stack NPU de RCDL: los archivos solo funcionan en RK3588 y RK3588S con el driver rknpu de los kernels BSP de Rockchip. El driver `rocket` de kernels mainline no esta soportado.
- Stack experimental: el runtime NPU de RCDL esta marcado como experimental y el formato `.rnpu` puede cambiar.
- Licencia de los datos de entrenamiento no declarada: aunque el codigo y los pesos son Apache-2.0, los terminos de los datos con los que se entrenaron los modelos no estan indicados por el proyecto upstream, lo que supone un riesgo para uso comercial.
- Sin capacidades de lenguaje: no soporta generacion de texto, razonamiento, codigo ni tool calling.
- Riesgo de sesgo y alucinacion: no hay informacion sobre sesgos demograficos del dataset de entrenamiento ni sobre tasas de falso positivo o falso negativo en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ruisv/rcdl-minifasnet)
- [Repositorio RCDL en GitHub](https://github.com/ruisv/rcdl)
- [Documentacion del stack NPU de RCDL](https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md)
- [Contrato de entrada de modelos RCDL](https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md)
- [Estado de licencias de modelos verificados](https://github.com/ruisv/rcdl/tree/main/model_zoo)
- [Imagenes de ejemplo (zidane.jpg)](https://github.com/ruisv/rcdl/tree/main/data/images)
- [Proyecto upstream Silent-Face-Anti-Spoofing](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing)
