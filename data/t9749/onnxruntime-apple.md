# t9749/onnxruntime-apple

## Resumen

Este repositorio no contiene un modelo de IA, sino una distribución binaria del runtime de inferencia ONNX Runtime en formato xcframework para plataformas Apple. Se trata de una compilación sin modificaciones de ONNX Runtime v1.24.2, generada a partir del código fuente oficial de Microsoft con su propio script de compilación para Apple (`tools/ci_build/github/apple/build_apple_framework.py`) y la configuración de build completa.

El autor, t9749, lo publica porque el paquete Swift oficial de Microsoft y su host binario han dejado de servir el framework para Apple. Por tanto, esta copia existe para poder usarse como `binaryTarget` en Swift Package Manager, lo que permite integrar inferencia ONNX en aplicaciones iOS y macOS mediante una dependencia declarativa en el `Package.swift`.

Su relevancia es práctica para desarrolladores que despliegan modelos ONNX en el ecosistema Apple: proporciona los slices necesarios (iOS arm64 para dispositivos, iOS Simulator x86_64 y macOS arm64/x86_64) y evita tener que compilar el runtime desde cero. No incluye pesos de modelo, tokenizador ni pipeline de inferencia; es infraestructura de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es el runtime ONNX Runtime v1.24.2) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el runtime soporta los formatos que ONNX Runtime acepte en tiempo de ejecucion) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (Copyright (c) Microsoft Corporation) |
| Formato de pesos | no disponible (distribucion en xcframework empaquetado como .zip) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red, dataset ni proceso de alineacion (RLHF/DPO) que describir. El artefacto es un binario compilado de ONNX Runtime 1.24.2 para Apple, construido con el script oficial de Microsoft y los ajustes de build por defecto de la compania.

La innovacion tecnica relevante es la seleccion de slices: incluye iOS arm64 para dispositivos fisicos, iOS Simulator x86_64 y macOS arm64 mas x86_64. No hay slice para simulador arm64 porque los kernels de XNNPACK para simulador no compilan contra el SDK de Xcode 26, y los valores por defecto de Microsoft se recortaron en consecuencia. Esta decision condiciona el desarrollo en Macs con Apple Silicon cuando se apunta al simulador.

## Capacidades

- Ejecucion de modelos en formato ONNX sobre iOS y macOS mediante el runtime estandar de Microsoft.
- Integracion como `binaryTarget` en Swift Package Manager, con URL y checksum declarados en el README.
- Soporte de los backends y ejecution providers que incluya la build oficial de ONNX Runtime 1.24.2 para Apple.
- Compatibilidad con dispositivos iOS arm64 y con macOS en arm64 y x86_64.
- No incluye capacidades de generacion de texto, vision, audio, tool calling ni agentes por si mismo; depende del modelo ONNX que cargue el desarrollador.
- No dispone de modo thinking ni de etiquetas think, al no ser un modelo de lenguaje.

## Casos de uso

- Inferencia on-device en apps iOS: empaquetar un modelo ONNX (por ejemplo, un clasificador de imagenes o un modelo pequeno de NLP) y ejecutarlo en el dispositivo con el runtime, sin depender de servicios en la nube.
- Apps macOS con Swift Package Manager: declarar el xcframework como `binaryTarget` y distribuir la app con inferencia local en Macs Intel y Apple Silicon.
- Prototipado rapido en Xcode: usar el slice de simulador x86_64 para iterar en el simulador de iOS sin recompilar ONNX Runtime.
- Pipelines de vision por computadora en movil: ejecutar modelos de deteccion o segmentacion exportados a ONNX dentro de una app de camara.
- Procesamiento de senal o audio local: cargar modelos ONNX de clasificacion o embeddings y ejecutarlos en el dispositivo para reducir latencia y preservar privacidad.
- Distribucion reproducible de dependencias: fijar una revision y un checksum concretos en el `Package.swift` para garantizar builds deterministas en CI.
- Sustitucion de la dependencia oficial retirada: migrar proyectos que usaban el paquete Swift de Microsoft hacia este host binario alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el consumo depende del modelo ONNX cargado y del dispositivo Apple, no del runtime en si.
- GPU recomendadas: no aplica en el sentido habitual; el runtime puede usar aceleracion por hardware segun los execution providers incluidos en la build oficial.
- Compatibilidad consumer: el xcframework esta pensado para iPhone e iPad (arm64) y para Mac con Apple Silicon o Intel.
- Opciones de despliegue: Swift Package Manager como `binaryTarget`; tambien puede integrarse manualmente en proyectos Xcode.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del modelo y del hardware.

## Comparativa con modelos similares

| Alternativa | Tipo | Plataformas | Licencia | Disponibilidad |
|---|---|---|---|---|
| t9749/onnxruntime-apple (este repo) | Runtime ONNX Runtime 1.24.2 en xcframework | iOS arm64, iOS Simulator x86_64, macOS arm64/x86_64 | MIT | Hugging Face, con checksum fijado |
| Paquete Swift oficial de Microsoft | Runtime ONNX Runtime via Swift Package | Apple (segun version) | MIT | Ya no sirve el framework Apple segun el autor |
| Build propia desde fuente | Runtime compilado por el usuario | Configurable | MIT | Requiere toolchain y script de Microsoft |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no tiene capacidades cognitivas; cualquier evaluacion de calidad debe hacerse sobre el modelo ONNX que se cargue.
- Ausencia de slice para simulador arm64: en Macs Apple Silicon, el simulador de iOS requerira el slice x86_64 o un dispositivo fisico, lo que puede afectar al flujo de desarrollo.
- Dependencia de una build concreta (1.24.2): actualizaciones de seguridad o correcciones de Microsoft no llegan automaticamente; hay que esperar una nueva publicacion del autor o compilar desde fuente.
- Host alternativo no oficial: el repositorio pertenece a un usuario individual, con 0 descargas y 0 likes en el momento de la consulta, por lo que la continuidad y el mantenimiento no estan garantizados.
- Verificacion de integridad: conviene comprobar el checksum indicado (`0ba4c160...`) antes de usar el binario en produccion.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright de Microsoft incluido en el LICENSE.
- Sin datos de benchmarks, latencia ni consumo energetico: no se puede afirmar ningun nivel de rendimiento sin medirlo en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t9749/onnxruntime-apple
- Codigo fuente de ONNX Runtime: https://github.com/microsoft/onnxruntime
- Script de compilacion Apple citado: `tools/ci_build/github/apple/build_apple_framework.py` dentro del repositorio de ONNX Runtime
- Paquete binario: https://huggingface.co/t9749/onnxruntime-apple/resolve/<revision>/onnxruntime-1.24.2.xcframework.zip (sustituir `<revision>` por la revision deseada)
