# Yoyojojo/APEX-Qwen4-35B-A3B-Phone

## Resumen

APEX-Qwen4-35B-A3B-Phone es un paquete de inferencia para Android que permite ejecutar Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros con unos 3 000 millones activos por token, en un telefono movil. Lo publica el usuario Yoyojojo en Hugging Face y no se distribuye como GGUF estandar, sino en un formato propio dividido en tronco, almacen de expertos, decodificadores (drafters) y bloques para NPU, que solo funciona con el motor APEX incluido.

El modelo base es una cuantizacion en 3 bits de davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF, y la ficha declara una ventana de contexto de 64 000 tokens (reducida automaticamente a 32 000 o 16 000 en telefonos con menos memoria). Su relevancia reside en que demuestra inferencia offline de un MoE de 35B en hardware de consumo movil: en un Snapdragon 8 Elite Gen 5 con 24 GB de RAM alcanza 18–27 tokens/s de generacion y 80–110 tokens/s de lectura de prompt, usando GPU via Vulkan y la NPU Hexagon de forma conjunta.

El repositorio incluye el motor, un dashboard en Termux y una API compatible con OpenAI en `http://127.0.0.1:28744/v1`, ademas de soporte de vision, decodificacion especulativa con MTP y herramientas de agente (shell, ficheros, web y MCP). La informacion publicada es parcial: faltan benchmarks estandarizados y detalles de la arquitectura y del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4; detalles de numero de capas, expertos y atencion no disponibles |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3 000 millones (3B) por token |
| Longitud de contexto | 64 000 tokens; 32 000 / 16 000 en telefonos con menos memoria, seleccion automatica |
| Tipos de cuantizacion | 3 bits (formato propietario de APEX: tronco, almacen de expertos, drafters y bloques NPU) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio de APEX (no GGUF estandar, pese a la etiqueta `gguf`); tamano del repo 34,3 GB |

## Arquitectura y entrenamiento

Se trata de un modelo MoE de 35B parametros totales y 3B activos por token, segun los datos de la model card. La ficha no especifica la profundidad, el numero de expertos, el mecanismo de atencion, la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO. El paquete incluye una variante calificada como "abliterated", es decir, con el comportamiento de rechazo atenuado, aunque no se describe el procedimiento seguido para ello.

El componente tecnico diferencial es el runtime APEX, desarrollado desde cero para Android. Emplea la GPU via Vulkan y la NPU Hexagon en paralelo tanto para la lectura del prompt (80–110 tokens/s) como para el codificador visual (una imagen procesada en aproximadamente 1 segundo), e incorpora decodificacion especulativa basada en MTP (multi-token prediction) para acelerar la generacion. La gestion de memoria mantiene los expertos "calientes" en RAM y transfiere el resto desde almacenamiento en telefonos de 12–16 GB, cuyos numeros de rendimiento no estan medidos. El servidor admite tres conversaciones simultaneas y una en cola.

## Capacidades

- Generacion de texto conversacional en ingles, con un rendimiento declarado de unos 18 tokens/s.
- Generacion y edicion de codigo con herramientas: la model card describe un agente que escribe, ejecuta y corrige codigo mediante sus herramientas.
- Procesamiento de imagenes (pipeline `image-text-to-text`), con el codificador de vision en la NPU.
- Llamada a herramientas y agentes: acceso a shell, ficheros, web y servidores MCP desde la interfaz de chat de APEX.
- Servidor compatible con OpenAI (`/v1`, nombre de modelo `qwen4-35b-a3b`), apto para integrarse con clientes que hablan ese protocolo.
- Decodificacion especulativa con drafters MTP integrados en el paquete.
- Multiusuario local: hasta tres conversaciones atendidas en paralelo con una en cola.
- Funcionamiento completamente offline una vez instalado.
- Variante "abliterated" que reduce los rechazos a peticiones.
- Panel de control en Termux con ocho pantallas (servidor, chat, graficas, informe del motor, sesiones, CPU/GPU/NPU y UI web) y lecturas de temperatura con limite de 90 °C.

## Casos de uso

- Asistente de programacion offline en movilidad: el agente de APEX escribe, ejecuta y corrige codigo directamente en Termux, por lo que sirve para depurar scripts o generar utilidades mientras no hay conexion.
- Automatizacion local via API compatible con OpenAI: cualquier cliente o agente que use el protocolo OpenAI puede apuntarse a `http://127.0.0.1:28744/v1` y delegar tareas a un modelo 35B que corre en el propio telefono, sin enviar datos a terceros.
- Investigacion sobre inferencia en edge: el caso de uso de referencia es medir y reproducir inferencia MoE en movil con GPU y NPU, con decodificacion especulativa MTP activada.
- Analisis de imagenes sin subida a la nube: el modelo procesa una imagen en aproximadamente un segundo en la NPU, util para tareas de campo donde no conviene subir documentos o fotos a un servidor.
- Agente de ficheros y shell para administracion del dispositivo: las herramientas shell, ficheros y MCP permiten automatizar tareas locales (organizar archivos, ejecutar comandos) supervisando las acciones desde el dashboard.
- Uso sin conectividad en entornos sensibles: el modelo y el motor se instalan una vez y funcionan sin internet, apto para entornos con restricciones de red o de privacidad.
- Pruebas de aplicaciones conversacionales multiusuario: con tres conversaciones concurrentes y una cola, sirve para validar la latencia y la estabilidad de un backend de chat en hardware movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos numericos son las mediciones propias del autor en un Red Magic 11 Pro (Snapdragon 8 Elite Gen 5, 24 GB, modo alto rendimiento):

| Metrica | Valor medido |
|---|---|
| Generacion escribiendo codigo | 18–27 tokens/s |
| Generacion en ingles | ~18 tokens/s |
| Lectura de prompt (GPU + NPU) | ~80–110 tokens/s |
| Lectura de imagen (codificador en NPU) | ~1 s |
| Contexto por conversacion | 64 000 tokens (32 000 / 16 000 en telefonos menores) |
| Conversaciones concurrentes | 3 activas + 1 en cola |
| Tamano de pesos del modelo completo | ~27 GB |

No hay comparaciones con otros modelos en la model card.

## Requisitos de hardware

- Telefono Android de 64 bits con 12 GB de RAM o mas y unos 40 GB de almacenamiento libre.
- Dispositivo de referencia y unico completamente ajustado: Snapdragon 8 Elite Gen 5 (Red Magic 11 Pro, 24 GB). En ese equipo se usan GPU (Vulkan) y NPU Hexagon a la vez; otros Snapdragon recientes deberian funcionar solo en GPU, segun el autor y sin probar.
- El autor anuncia soporte ajustado para Snapdragon 8 Gen 3 (por ejemplo Galaxy S24 Ultra) y una aplicacion Android de un toque como trabajo futuro.
- En telefonos de 12–16 GB parte de los expertos se transfiere desde almacenamiento; el rendimiento en esos casos no se ha medido.
- Despliegue: exclusivamente el runtime APEX (`install.sh`, `apex-api`, `apex-test`, `apex-stop`, `apex-update`), lanzado desde Termux o NewTermux. No aplican llama.cpp, Ollama, LM Studio ni vLLM: la model card advierte explicitamente de que las plantillas automaticas de Hugging Face para esos motores no sirven para este repositorio.
- Interfaz web accesible en `http://127.0.0.1:28744` y API compatible con OpenAI en `http://127.0.0.1:28744/v1`.
- Recomendaciones termicas del autor: base de refrigeracion en sesiones largas y "bypass charging" en telefonos que lo permitan, con limite de temperatura configurado en 90 °C.
- Latencia y throughput en GPU de escritorio, servidor o otros conjuntos de hardware: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks publicados para comparar por rendimiento. A continuacion se comparan datos verificables del paquete con alternativas de la misma categoria:

| Aspecto | APEX-Qwen4-35B-A3B-Phone | Qwen4-35B-A3B-Cloudroom-GGUF (base) | Modelos GGUF genericos en llama.cpp/Ollama |
|---|---|---|---|
| Parametros totales / activos | 35B / 3B | 35B / 3B | Segun el modelo elegido |
| Contexto | 64K (32K/16K en moviles menores) | No disponible en esta ficha | Segun el modelo |
| Cuantizacion | 3 bits en formato APEX | GGUF del modelo base | GGUF (Q2 a Q8) |
| Motor de ejecucion | APEX (exclusivo, Android/Termux) | No disponible en esta ficha | llama.cpp, Ollama, LM Studio, vLLM |
| Uso de NPU Hexagon | Si, junto con GPU Vulkan | No disponible en esta ficha | No |
| Serving compatible OpenAI | Si, en localhost con concurrencia 3+1 | No disponible en esta ficha | Ollama y vLLM si |
| Licencia | Apache 2.0 | No disponible en esta ficha | Variable |
| Rendimiento medido | 18–27 tok/s en Snapdragon 8 Elite Gen 5 | No disponible en esta ficha | Depende del hardware |

La diferencia critica es el formato de pesos y el motor: el paquete de APEX no es portable a ecosistemas GGUF estandar, mientras que las alternativas genericas ganan en portabilidad y pierden el uso de la NPU y el ajuste especifico para movil.

## Limitaciones y advertencias

- No es un GGUF estandar: solo funciona con el motor APEX. Los botones y fragmentos de "Use this model" de Hugging Face (llama.cpp, Ollama, LM Studio, vLLM) no son aplicables, y el tamano, la arquitectura y la cuantizacion detectados automaticamente en la pagina pueden no corresponder.
- Solo soporta ingles; no hay datos de otros idiomas.
- No se han publicado resultados de benchmarks; las unicas prestaciones conocidas son mediciones de un solo telefono en modo alto rendimiento y con refrigeracion activa en ejecuciones sostenidas.
- El rendimiento en telefonos de 12–16 GB, donde los expertos se transfieren desde almacenamiento, no esta medido, y otros Snapdragon solo deberian funcionar en GPU sin pruebas.
- El paquete esta marcado como "abliterated", lo que reduce los rechazos y puede aumentar la probabilidad de salidas inapropiadas; requiere filtros adicionales en produccion.
- Riesgo de alucinacion propio de un modelo de 35B cuantizado a 3 bits, no cuantificado en ningun benchmark publicado.
- La descarga es de unos 33 GB (repositorio de 34,3 GB) y necesita alrededor de 40 GB libres; la instalacion depende de Termux o NewTermux y de una linea de comandos, no del paquete de Play Store.
- El uso sostenido calienta el dispositivo; el propio autor recomienda refrigeracion externa y limitar la temperatura a 90 °C.
- Aunque la licencia declarada es Apache 2.0, la ficha no documenta las condiciones del modelo base cuantizado; conviene revisarlas antes de un uso comercial.
- El proyecto lo mantiene un autor individual y esta muy reciente (creado el 20 de diciembre de 2026), con 0 "likes"; no hay historial de estabilidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yoyojojo/APEX-Qwen4-35B-A3B-Phone
- Modelo base: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF
- Script de instalacion: https://huggingface.co/Yoyojojo/APEX-Qwen4-35B-A3B-Phone/resolve/main/install.sh
- NewTermux (APK recomendado): https://github.com/The412Banner/NewTermux/releases/latest
- Termux en F-Droid: https://f-droid.org/packages/com.termux/
- Termux en GitHub: https://github.com/termux/termux-app/releases
- API local (una vez instalado): http://127.0.0.1:28744/v1
- Interfaz web local (una vez instalado): http://127.0.0.1:28744
