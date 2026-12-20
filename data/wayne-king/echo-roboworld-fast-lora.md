# Wayne-King/Echo-RoboWorld-Fast-LoRA

## Resumen

Echo-RoboWorld Fast LoRA es un adaptador LoRA ligero (unos 92 MB) sobre el modelo base MiniMax-H3 (variante Ref2VA) desarrollado por Wayne-King, publicado como parte del trabajo de investigacion Echo-RoboWorld (arXiv:2612.18985). No es un modelo de lenguaje, sino un adaptador de destilacion de pocos pasos (8-step) con atencion dispersa VSA (Video Sparse Attention) orientado a la generacion de video condicionada por acciones para robótica y IA encarnada.

Su proposito es acelerar el despliegue de un world model robotico accion-condicionado: permite generar rollouts de video por lotes en 8 pasos sobre MiniMax-H3 sin tener que descargar el DiT fusionado completo de 62 GB. Ademas incluye un embedder espacial de acciones EEF (end-effector) calibrado de 127 KB para condicionamiento bimanual.

Es relevante porque reduce drásticamente los requisitos de almacenamiento y computo para experimentar con world models roboticos sobre un backbone de video generativo de gran escala, manteniendo la compatibilidad con el ecosistema MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre un DiT (MiniMax-H3, variante Ref2VA) con atencion dispersa VSA y destilacion few-step |
| Parametros totales | No disponible (adaptador de ~92 MB; el modelo base DiT fusionado ocupa ~62 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (salida de video: 243 frames a 24 fps, canvas 480x832) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-research (sujeta a MiniMax H3 Community License Agreement) |
| Formato de pesos | safetensors (student_lora.safetensors, action_embedder.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 (`r2_s1000`) destilado a 8 pasos sobre MiniMax-H3 Ref2VA, un modelo de difusion transformer (DiT) para generacion de video. Incorpora Video Sparse Attention (VSA) para reducir el coste de atencion en secuencias de video largas, y se apoya en tecnicas de destilacion few-step (referenciadas en el repositorio como `h3_dmd.py` y `h3_vsa_triton_student.py`) para colapsar el muestreo en 8 pasos. Incluye tambien un embedder residual espacial de 6 canales para acciones EEF (`eef_spatial`), calibrado para condicionamiento bimanual.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o frames de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El adaptador esta pensado para usarse junto con el modelo base MiniMax-H3 y el codigo del repositorio Echo-RoboWorld, que documenta la aceleracion (VSA, destilacion y decodificacion rapida opcional TAEH3).

## Capacidades

- Generacion de video condicionada por acciones (action-conditioned video generation) para escenarios roboticos.
- Rollouts de world model robotico por lotes con muestreo acelerado en 8 pasos.
- Condicionamiento espacial bimanual mediante el embedder EEF de 6 canales.
- Generacion image-to-video (pipeline_tag: image-to-video) sobre el backbone MiniMax-H3.
- Aceleracion mediante atencion dispersa VSA y destilacion few-step.
- Compatibilidad con el ecosistema MiniMax-H3 y con el repositorio Echo-RoboWorld.
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes ni multilingues; el adaptador no es un modelo de lenguaje.

## Casos de uso

- Generacion de datos sinteticos para entrenamiento robotico: el adaptador permite producir rollouts de video condicionados por trayectorias de efector final, utiles para aumentar datasets de manipulacion sin recoger datos reales.
- Simulacion de politicas bimanuales: gracias al embedder EEF de 6 canales, se pueden condicionar secuencias de acciones de dos brazos y visualizar el resultado previsto antes de ejecutarlo en hardware.
- Evaluacion rapida de world models: con 8 pasos de muestreo y VSA se pueden lanzar barridos de configuraciones o comparativas de politicas en menos tiempo que con el DiT completo.
- Prototipado en investigacion de IA encarnada: al ocupar menos de 100 MB, el adaptador se integra en flujos de experimentacion sobre MiniMax-H3 sin necesidad de almacenar el modelo fusionado de 62 GB.
- Planificacion basada en modelos (model-based planning): los rollouts generados pueden alimentar bucles de planificacion donde el robot evalua acciones candidatas antes de ejecutarlas.
- Demostraciones y visualizacion de trayectorias: generacion de clips de 243 frames a 24 fps en canvas 480x832 para inspeccionar cualitativamente el comportamiento previsto de una politica.
- Integracion en pipelines de investigacion reproducibles: el paquete incluye `adapter_config.json` con valores por defecto de canvas y pasos, lo que facilita la reproduccion de experimentos del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa unos 92 MB (mas 127 KB del embedder), pero la inferencia requiere cargar el modelo base MiniMax-H3, cuyo DiT fusionado ocupa aproximadamente 62 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; dependera del backbone MiniMax-H3 y de la resolucion (480x832, 243 frames a 24 fps).
- GPU recomendadas: no disponible; por el tamano del backbone se espera necesario hardware de datacenter (A100, H100 o similar), aunque no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se usa con el repositorio Echo-RoboWorld y el modelo base MiniMax-H3; se menciona decodificacion rapida opcional TAEH3 y kernels Triton para VSA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la destilacion a 8 pasos y VSA estan disenados para reducir el coste frente al muestreo completo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo-RoboWorld Fast LoRA | LoRA adapter sobre MiniMax-H3 | ~92 MB (adaptador) | 243 frames @ 24 fps, 480x832 | minimax-h3-community-research | Hugging Face |
| Echo-RoboWorld-Base | DiT fusionado completo | ~62 GB | No disponible | No disponible | Hugging Face (Wayne-King/Echo-RoboWorld-Base) |
| MiniMax-H3 (Ref2VA) | Modelo base de video | No disponible | No disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |

No se dispone de informacion sobre otros world models roboticos comparables en los datos proporcionados.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere el modelo base MiniMax-H3 para funcionar.
- Licencia restrictiva: minimax-h3-community-research, sujeta al MiniMax H3 Community License Agreement; el uso comercial puede estar limitado y debe revisarse el texto de la licencia upstream.
- No se documentan idiomas soportados ni capacidades de texto; no debe usarse como modelo de lenguaje.
- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento cuantitativo no esta verificado.
- Riesgo de artefactos o alucinacion visual en rollouts generados: al ser un modelo generativo de video, las predicciones no garantizan fidelidad fisica.
- El adaptador esta destilado a 8 pasos; la calidad puede degradarse respecto al muestreo completo del modelo base.
- No se especifican sesgos conocidos ni limitaciones de contexto en la informacion disponible.
- Requiere el codigo del repositorio Echo-RoboWorld (kernels Triton, scripts de VSA y destilacion) para el flujo completo de aceleracion.

## Enlaces

- Hugging Face: https://huggingface.co/Wayne-King/Echo-RoboWorld-Fast-LoRA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base fusionado: https://huggingface.co/Wayne-King/Echo-RoboWorld-Base
- Paper (arXiv): https://arxiv.org/abs/2612.18985
- Paper en HF: https://huggingface.co/papers/2612.18985
- Web del proyecto: https://waynejin0918.github.io/echo-roboworld-page/
- Repositorio GitHub: https://github.com/WayneJin0918/Echo-RoboWorld
- Licencia upstream: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/12253298adb81e36757eabebb81d2ba1c0cc70cc/LICENSE
