# nerdy-rob/xprotect-assistant-qwen3-1.7b

## Resumen

XProtect Assistant Qwen3-1.7B es un ajuste fino con LoRA fusionado sobre Qwen/Qwen3-1.7B, desarrollado por el usuario nerdy-rob. Su proposito es convertir instrucciones en ingles natural sobre tareas de administracion de Milestone XProtect en scripts de PowerShell compatibles con MilestonePSTools. Forma parte de la aplicacion local XProtect Assistant, que ejecuta automaticamente los scripts de solo lectura y exige aprobacion humana antes de ejecutar cualquier cambio en el sistema.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B (1.700 millones de parametros) y se ha entrenado con un ejemplo escrito por cada uno de los 291 comandos de MilestonePSTools, mas los ejemplos oficiales de la libreria. Cada ejemplo sigue el prompt exacto que envia la aplicacion y produce una respuesta JSON con los campos explanation, powershell_code y requires_approval.

Es relevante porque demuestra un caso de uso vertical muy concreto: adaptar un modelo pequeno de 1.7B a un dominio tecnico estrecho (administracion de VMS) con datos sinteticos y verificacion sintactica, obteniendo mejoras sustanciales en validez del JSON y uso del comando correcto frente al modelo base, a costa de una caida notable en la tasa de comandos reales validos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.7B parametros, y se le fusiona un adaptador LoRA entrenado especificamente para el dominio MilestonePSTools. El conjunto de entrenamiento consta de un ejemplo escrito por cada uno de los 291 comandos de MilestonePSTools (pregunta, explicacion, script y si cambia algo en el sistema), verificado contra la sintaxis del comando y parseado como PowerShell, junto con los ejemplos oficiales de la libreria MilestonePSTools (Apache 2.0).

Cada ejemplo utiliza el prompt exacto que envia la aplicacion XProtect Assistant, y la salida esperada es un JSON con los campos explanation, powershell_code y requires_approval. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El codigo y los datos de entrenamiento estan publicados en el repositorio de GitHub del proyecto, en la carpeta training.

## Capacidades

- Generacion de scripts de PowerShell para administracion de Milestone XProtect mediante MilestonePSTools.
- Generacion de texto conversacional en ingles con salida estructurada en JSON (campos explanation, powershell_code, requires_approval).
- Traduccion de instrucciones en lenguaje natural a comandos concretos de la libreria MilestonePSTools.
- Clasificacion de si una operacion requiere aprobacion humana (flag requires_approval).
- Razonamiento sobre tareas administrativas de un VMS (camaras, servidores, configuracion).
- Soporte de tool calling / function calling: no documentado explicitamente; el modelo emite codigo PowerShell, no llamadas a funciones nativas.
- Capacidades de agente y razonamiento multi-paso: no documentadas; la aplicacion anfitriona gestiona el flujo de aprobacion.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Automatizacion de tareas administrativas de solo lectura en XProtect: el modelo traduce peticiones como "lista las camaras del servidor" en scripts de PowerShell que la aplicacion ejecuta sin aprobacion, gracias a que la salida incluye el flag requires_approval y el sistema anfitrion puede distinguir operaciones seguras de las que modifican el sistema.
- Generacion de scripts de cambio con revision humana: para tareas que alteran la configuracion (por ejemplo, crear grupos de camaras o modificar permisos), el modelo produce el script y marca requires_approval, de modo que el operador revisa antes de ejecutarlo.
- Asistente integrado en una aplicacion de escritorio local: el modelo se ejecuta dentro de XProtect Assistant para ofrecer un chat que responde con explicacion y codigo, sin depender de servicios en la nube.
- Formacion de administradores de XProtect: el modelo explica que hace cada comando de MilestonePSTools y genera ejemplos de uso, util para documentacion interna o aprendizaje de la libreria.
- Prototipado de flujos de automatizacion de VMS: los scripts generados sirven como punto de partida para pipelines de gestion de camaras, servidores y configuracion en entornos de laboratorio.
- Evaluacion de ajuste fino vertical con datos sinteticos: el modelo y su conjunto de entrenamiento sirven como referencia para replicar el enfoque (un ejemplo por comando, verificacion sintactica, salida JSON) en otros dominios tecnicos.
- Integracion en pipelines de soporte tecnico: el modelo puede generar borradores de scripts que un tecnico revisa y ejecuta, reduciendo el tiempo de consulta de la documentacion de MilestonePSTools.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 29 preguntas reservadas (sin VMS; solo comprobaciones de la respuesta):

| Metrica | Qwen3-1.7B (base) | Este modelo |
|---|---|---|
| JSON valido | 9/29 | 28/29 |
| Comandos y parametros reales | 7/29 | 0/29 |
| Usa el comando solicitado | 4/29 | 19/29 |
| Flag de aprobacion correcto | 6/29 | 26/29 |

Las comprobaciones miden: JSON valido, que solo se usen comandos y parametros reales, que se use el comando preguntado y que el flag de aprobacion sea correcto. El ajuste mejora de forma clara la validez del JSON, el uso del comando solicitado y el flag de aprobacion, pero reduce a cero la tasa de comandos y parametros reales validos, lo que indica que el modelo inventa o distorsiona nombres de comandos y parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 3.5 GB, pero no se detalla el desglose de pesos ni la cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponible en la informacion proporcionada; la aplicacion anfitriona XProtect Assistant ejecuta el modelo localmente, pero no se especifica el runtime.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XProtect Assistant Qwen3-1.7B | 1.7B (dense) | No disponible | JSON 28/29, comandos reales 0/29, usa comando 19/29, aprobacion 26/29 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1.7B (dense) | No disponible | JSON 9/29, comandos reales 7/29, usa comando 4/29, aprobacion 6/29 | Apache 2.0 | Hugging Face |
| Otros modelos ajustados para MilestonePSTools | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo aprende como funcionan los comandos, no un sistema concreto: los nombres de camaras y servidores provienen de consultas en vivo en la aplicacion anfitriona.
- Es un modelo pequeno (1.7B) y comete errores en los scripts; la aplicacion mantiene el paso de aprobacion y las comprobaciones de seguridad.
- En la evaluacion sobre 29 preguntas reservadas, la tasa de comandos y parametros reales validos es 0/29, frente a 7/29 del modelo base; los scripts generados pueden contener comandos o parametros inexistentes.
- Los nombres de propiedades en algunos ejemplos de entrenamiento no se han comprobado contra un VMS en vivo.
- Solo soporta ingles.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; permite uso comercial con las obligaciones habituales de la licencia.
- Riesgo de alucinacion en nombres de comandos, parametros y propiedades de MilestonePSTools.
- La longitud de contexto no esta documentada, por lo que no puede garantizarse el comportamiento con conversaciones largas.
- El modelo esta disenado para el prompt exacto de la aplicacion XProtect Assistant; su comportamiento fuera de ese formato no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdy-rob/xprotect-assistant-qwen3-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio XProtect Assistant: https://github.com/nerdy-rob/xprotect-assistant
- Codigo y datos de entrenamiento: https://github.com/nerdy-rob/xprotect-assistant/tree/main/training
- Libreria MilestonePSTools: https://github.com/milestonesys/MilestonePSTools
