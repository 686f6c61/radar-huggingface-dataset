# Phyl0x/TALOS-Unitree-G1-RL

## Resumen

TALOS-Unitree-G1-RL es un conjunto de políticas de aprendizaje por refuerzo (PPO y SAC) para el control motor y la navegación autónoma de dos robots comerciales de Unitree: el humanoide G1 (29 grados de libertad) y el cuadrúpedo Go2. Lo desarrolla el colectivo de ingenieros TALOS, formado por estudiantes de la ENSTA Bretagne, en el marco del Hackathon Robot Humanoide Defensa 2026 organizado por la AID y Agorize. El repositorio no contiene un modelo de lenguaje, sino pesos de políticas entrenadas en simulación (MuJoCo) y exportadas en formato ONNX para su despliegue sobre ROS 2.

El problema que aborda es la locomoción robusta en entornos no estructurados: ascenso de escaleras, cruce de escombros y pendientes de hasta 30 grados para el humanoide, y patrullaje rápido con cartografía SLAM 3D para el cuadrúpedo. Es relevante por su carácter abierto (licencia MIT) y por demostrar un flujo completo de entrenamiento en simulación y transferencia a hardware real de bajo coste dentro de un contexto de robótica de defensa.

La información publicada es escasa: la model card describe tres artefactos ONNX y el contexto del hackathon, pero no detalla arquitecturas de red, hiperparámetros, número de pasos de entrenamiento ni métricas de rendimiento. Los datos que figuran a continuación reflejan exclusivamente lo disponible en la documentación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de aprendizaje por refuerzo (PPO y SAC) sobre redes neuronales; arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación en ONNX; cuantización no documentada) |
| Idiomas soportados | fr, en (documentación y metadatos; no aplica a la política) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa tres políticas diferenciadas: `g1_stair_climb_ppo.onnx` para el ascenso de escaleras del humanoide G1, `g1_rubble_traversal_ppo.onnx` para el cruce de escombros y pendientes de hasta 30 grados, y `go2_recon_scout.onnx` para patrullaje rápido y SLAM 3D del cuadrúpedo Go2. Las dos primeras emplean PPO (Proximal Policy Optimization) y el autor menciona SAC (Soft Actor-Critic) como familia de algoritmos utilizada en el proyecto, aunque no se especifica qué política concreta usa cada uno.

El entrenamiento se realiza en simulación con MuJoCo, según las etiquetas del repositorio, y el despliegue previsto es sobre ROS 2. No se documentan el número de pasos de entrenamiento, la composición de los dominios de entrenamiento, las técnicas de aleatorización de dominio ni si hubo ajuste fino en hardware real. Tampoco se detalla la topología de las redes (capas, unidades, entradas y salidas) ni el proceso de exportación a ONNX.

## Capacidades

- Locomoción dinámica del humanoide Unitree G1 con 29 grados de libertad.
- Ascenso de escaleras mediante la política `g1_stair_climb_ppo`.
- Cruce de escombros y circulación por pendientes de hasta 30 grados mediante `g1_rubble_traversal_ppo`.
- Patrullaje rápido del cuadrúpedo Unitree Go2 con la política `go2_recon_scout`.
- Cartografía SLAM 3D para el cuadrúpedo, según la descripción del autor.
- Función de relais de telecomunicaciones atribuida al Go2 en el contexto del hackathon.
- Integración con ROS 2 para el despliegue sobre los robots.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Inspección de infraestructuras dañadas: el humanoide G1 puede ascender escaleras y cruzar escombros en edificios colapsados, usando las políticas `g1_stair_climb_ppo` y `g1_rubble_traversal_ppo` para mantener la locomoción en terrenos irregulares.
- Búsqueda y rescate en entornos de desastre: el cuadrúpedo Go2, con `go2_recon_scout`, puede patrullar zonas de acceso difícil y generar mapas SLAM 3D que orienten a los equipos humanos.
- Exploración perimetral de instalaciones: el patrullaje rápido del Go2 permite cubrir perímetros de forma autónoma y repetible, con la política entrenada para desplazamientos ágiles en exterior.
- Reconocimiento en pendientes pronunciadas: la política de cruce de escombros del G1 está entrenada para pendientes de hasta 30 grados, útil en taludes, obras y terreno montañoso.
- Relais de comunicaciones en campo: el Go2 puede actuar como nodo móvil de telecomunicaciones en zonas sin cobertura, según la función descrita por el autor.
- Investigación y docencia en robótica: al ser pesos ONNX con licencia MIT, sirven como base reproducible para estudiar transferencia simulación-real, PPO y SAC en MuJoCo con ROS 2.
- Prototipado de pipelines de control: los tres artefactos pueden integrarse en un stack ROS 2 para comparar políticas de locomoción entre humanoide y cuadrúpedo en un mismo entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de políticas de control exportadas a ONNX, el requisito depende del tamaño de las redes, que no se documenta; en la práctica suelen ser modelos pequeños ejecutables en CPU.
- GPU recomendadas: no disponible. Para el entrenamiento en MuJoCo se suele requerir GPU, pero el autor no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible. La inferencia ONNX de políticas de control suele caber en hardware de consumo, pero no hay confirmación del autor.
- Opciones de despliegue: ONNX Runtime y ROS 2, según la documentación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Robots objetivo | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TALOS-Unitree-G1-RL | Políticas RL | Unitree G1 y Go2 | PPO / SAC | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos equivalentes de locomoción para Unitree G1 o Go2 con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La documentación es muy escasa: no hay arquitecturas, hiperparámetros, métricas ni detalles de entrenamiento, lo que dificulta evaluar la calidad de las políticas.
- No se documenta la brecha simulación-real ni si las políticas se han validado en hardware físico; el rendimiento en el robot real es incierto.
- El entrenamiento se realiza en MuJoCo, por lo que los resultados pueden degradarse ante condiciones no modeladas (superficies, cargas, desgaste de actuadores).
- El proyecto nace en un hackathon de defensa; conviene revisar el uso previsto y las implicaciones éticas antes de reutilizarlo.
- La licencia MIT permite uso comercial, pero no se ofrece garantía alguna sobre el comportamiento de las políticas.
- Los idiomas declarados (fr, en) se refieren a la documentación, no a capacidades del modelo.
- No hay evidencia de sesgos en el sentido de modelos de lenguaje, pero sí posibles sesgos de dominio derivados de los escenarios de entrenamiento del hackathon.
- Riesgo de alucinación no aplica: no es un modelo generativo de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phyl0x/TALOS-Unitree-G1-RL
- Hackathon Robot Humanoide Defensa 2026 (AID / Agorize): no disponible como enlace directo en la información proporcionada
- Documentación de MuJoCo: no disponible en la información proporcionada
- Documentación de ROS 2: no disponible en la información proporcionada
