# zhengzhou/MFM-VLA

## Resumen

MFM-VLA es una coleccion de checkpoints de Vision-Language-Action (VLA) derivados de pi0.5, adaptados para tareas de manipulacion robotica. Lo desarrolla un equipo de la University of Science and Technology of China (autores: Guangting Zheng, Shaoxuan Wang, Yu Yuan, Zhipeng Tang, Jiajun Deng y Yanyong Zhang) en el marco del trabajo "Ground, Guide, Act: Improving VLA Spatial Generalization with Multimodal Foundation Models" (arXiv:2611.31452). El modelo resuelve el problema de la generalizacion espacial en politicas VLA: en lugar de depender unicamente de la imitacion de trayectorias, incorpora senales de modelos fundacionales multimodales para mejorar la localizacion y el guiado de la accion.

El repositorio incluye dos checkpoints principales: `mfm-vla-pi05-libero-pro`, orientado a manipulacion de escritorio con un Franka de 7 DoF sobre el benchmark LIBERO-PRO (16 suites de perturbacion), y `mfm-vla-pi05-robocasa365`, orientado a manipulacion movil en cocina con un PandaOmron de 12 DoF sobre RoboCasa365 (50 tareas). Ademas, el metodo se evalua sobre ALOHA-Sim-PRO reutilizando el checkpoint pi0 de ALOHA de OpenPI sin ajuste fino de pesos. Es relevante ahora porque propone una via para reducir la brecha de rendimiento entre politicas VLA entrenadas en simulacion y su robustez ante perturbaciones espaciales, un cuello de botella habitual en robotica de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (modelo fundacional multimodal con cabeza de accion), integrada en el framework OpenPI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robotica; no se documentan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de OpenPI (libreria `openpi`); tamano del repo 24,9 GB |

## Arquitectura y entrenamiento

MFM-VLA parte de la familia pi0.5 de Vision-Language-Action y la adapta mediante el framework OpenPI. La arquitectura combina un backbone de modelo fundacional multimodal (vision-lenguaje) con una cabeza de politica que emite acciones continuas para el robot. El enfoque del trabajo "Ground, Guide, Act" anade senales de grounding espacial y guiado procedentes de modelos fundacionales multimodales para mejorar la generalizacion ante cambios de posicion, orientacion y disposicion de objetos, en lugar de confiar solo en la imitacion de trayectorias.

El checkpoint de LIBERO-PRO se entrena con 14.075 trayectorias (6.350 oficiales, 5.597 de recuperacion y 2.128 de aumento espacial), equivalentes a 2,087 millones de fotogramas, durante 10.000 pasos con EMA de 0,999. El checkpoint de RoboCasa365 se entrena con 1.437 trayectorias de tareas vistas (excluyendo estrictamente las 16 tareas Composite-Unseen), durante 7.500 pasos acumulados con EMA de 0,999. En ALOHA-Sim-PRO no se realiza ajuste fino de pesos: se emplea directamente el checkpoint pi0 de ALOHA de OpenPI. No se documentan en la informacion disponible detalles sobre el dataset de preentrenamiento base, el uso de RLHF/DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de acciones roboticas continuas para manipulacion (7 DoF en Franka de escritorio; 12 DoF en PandaOmron movil).
- Percepcion visual y comprension de instrucciones en lenguaje natural como entrada de la politica VLA.
- Generalizacion espacial ante perturbaciones: el checkpoint de LIBERO-PRO se evalua sobre 16 suites de perturbacion.
- Soporte de politicas modulares "Code Policy" que mejoran el rendimiento agregado (hasta 84,4% en LIBERO-PRO y 30,3% en RoboCasa365).
- Enrutado por suite o por tarea en configuraciones de ablacion (75,1% suite-routed y 78,5% task-routed sobre un split de 800 episodios).
- Manipulacion movil en entornos de cocina (RoboCasa365, 50 tareas).
- Integracion con el ecosistema OpenPI para servir politicas como servidor.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, vision general, audio ni multilingueismo en el sentido de LLM.

## Casos de uso

- Manipulacion de escritorio en simulacion: usar `mfm-vla-pi05-libero-pro` para evaluar politicas de Franka de 7 DoF sobre las 16 suites de perturbacion de LIBERO-PRO, comparando contra la linea base pi0.5 (69,8% frente a 54,9%).
- Manipulacion movil en cocina: desplegar `mfm-vla-pi05-robocasa365` sobre PandaOmron de 12 DoF en las 50 tareas de RoboCasa365, con exclusion de tareas Composite-Unseen para medir generalizacion.
- Investigacion en generalizacion espacial: emplear los checkpoints como referencia reproducible para estudiar el efecto de anadir senales de grounding y guiado de modelos fundacionales multimodales.
- Servido de politicas VLA en produccion de laboratorio: levantar el servidor de politica con `scripts/serve_vla_policy.sh` en los puertos 8130 (LIBERO-PRO) y 8170 (RoboCasa365) para integrarlo en bucles de control.
- Evaluacion de politicas modulares: combinar el checkpoint con la extension "Code Policy" para medir la mejora de rendimiento en tareas de manipulacion.
- Transferencia sin ajuste fino: reutilizar el checkpoint pi0 de ALOHA de OpenPI en ALOHA-Sim-PRO para elevar la tasa de exito media ante perturbaciones de 23,5% a 97,5%.
- Linea base para nuevos metodos VLA: usar los checkpoints adaptados como punto de partida para experimentos de robustez espacial en robotica.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado MFM-VLA | Linea base pi0.5 |
|---|---|---|---|
| LIBERO-PRO (8.000 episodios, 16 suites) | `pi05_libero_dense_v3` | 69,8% overall | 54,9% |
| LIBERO-PRO con Code Policy | `pi05_libero_dense_v3` | 84,4% | no disponible |
| LIBERO-PRO ablation (800 episodios, suite-routed) | `pi05_libero_dense_v3` | 75,1% | no disponible |
| LIBERO-PRO ablation (800 episodios, task-routed) | `pi05_libero_dense_v3` | 78,5% | no disponible |
| RoboCasa365 (2.500 episodios, 50 tareas) | `pi05_robocasa_dense_v2` | 20,5% overall | 16,9% |
| RoboCasa365 con extension Code Policy | `pi05_robocasa_dense_v2` | 30,3% | no disponible |
| ALOHA-Sim-PRO (perturbation average success) | pi0 ALOHA de OpenPI sin ajuste fino | 97,5% | 23,5% |

## Requisitos de hardware

- El tamano del repositorio es de 24,9 GB, lo que sugiere checkpoints de gran tamano; no se documenta el numero de parametros ni la VRAM exacta necesaria.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la informacion disponible.
- No se confirma si el modelo cabe en GPU de consumo; el tamano del repo (24,9 GB) sugiere que se requiere al menos una GPU con VRAM alta o cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: servidor de politica de OpenPI mediante `scripts/serve_vla_policy.sh` (puertos 8130 para LIBERO-PRO y 8170 para RoboCasa365). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MFM-VLA (LIBERO-PRO) | no disponible | no disponible | 69,8% overall; 84,4% con Code Policy | Apache 2.0 | Hugging Face (zhengzhou/MFM-VLA) |
| MFM-VLA (RoboCasa365) | no disponible | no disponible | 20,5% overall; 30,3% con Code Policy | Apache 2.0 | Hugging Face (zhengzhou/MFM-VLA) |
| pi0.5 base (referencia) | no disponible | no disponible | 54,9% en LIBERO-PRO; 16,9% en RoboCasa365 | no disponible en esta ficha | OpenPI |
| pi0 ALOHA (OpenPI) | no disponible | no disponible | 23,5% en ALOHA-Sim-PRO (perturbation average) | no disponible en esta ficha | OpenPI |

No se dispone de datos de parametros, contexto ni licencia de los modelos base pi0.5 y pi0 en la informacion proporcionada; se indican como "no disponible". No se han identificado otros modelos VLA comparables en la busqueda web realizada.

## Limitaciones y advertencias

- El rendimiento absoluto en RoboCasa365 es bajo (20,5% overall; 30,3% con Code Policy), lo que limita su uso directo en produccion sin mejoras adicionales.
- El checkpoint de LIBERO-PRO se evalua en simulacion (LIBERO-PRO); no hay evidencia documentada de transferencia a robot real en la informacion disponible.
- El checkpoint de RoboCasa365 excluye estrictamente las 16 tareas Composite-Unseen del entrenamiento, por lo que su rendimiento en esas tareas no esta cubierto por los datos de entrenamiento.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma; al ser un modelo VLA orientado a robotica, estas categorias no aplican del mismo modo que en LLM de texto.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni terminos de uso de los modelos base pi0.5/pi0 de los que deriva.
- El modelo depende del framework OpenPI y de la instalacion de configuraciones especificas (`openpi_configs/install_into_openpi.py`); no es un checkpoint autonomo fuera de ese ecosistema.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zhengzhou/MFM-VLA
- Paper arXiv: https://arxiv.org/abs/2611.31452
- PDF arXiv: https://arxiv.org/pdf/2611.31452
- Project Page: https://tom-zgt.github.io/MFM-VLA/
- GitHub Code: https://github.com/Tom-zgt/MFM-VLA
- OpenPI (framework): https://github.com/Physical-Intelligence/openpi
