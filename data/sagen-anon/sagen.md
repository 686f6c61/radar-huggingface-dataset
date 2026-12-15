# sagen-anon/SAGEN

## Resumen

SAGEN (Session-Agenda GENerator) es un sistema generativo de trafico de red etiquetado en formato PCAP, orientado a la creacion de datasets sinteticos para deteccion de intrusiones. Lo desarrolla el autor anonimo `sagen-anon` (anonimizado para revision doble ciego) y se distribuye en Hugging Face con una licencia `other`. El sistema descompone la generacion en tres etapas: un modelo de escenario que convierte un JSON de escenario en una agenda de sesiones, un modelo de sesion basado en Transformer que genera los paquetes de cada sesion como tokens, y un renderizador determinista que escribe el PCAP final junto con flujos etiquetados (NFStream) y ground truth por sesion.

La relevancia del proyecto radica en la escasez de trafico etiquetado real para IDS: SAGEN permite generar trafico sintetico etiquetado a partir de escenarios declarativos. Se entrenan variantes sobre CIC-IDS2017 (red empresarial) y CTU-13 (red de campus). El modelo de sesion de SAGEN-CIC tiene 29,6 millones de parametros y un vocabulario de 6.191 tokens; la variante conjunta (SAGEN-Joint) amplia el vocabulario a 9.198 tokens. El repositorio ocupa 0,4 GB y se publica como pesos PyTorch (`best.pt`), no como safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de sesion "packet Transformer"); modelo de escenario tipo agenda Transformer |
| Parametros totales | 29,6 M (modelo de sesion de SAGEN-CIC); no disponible para el resto de variantes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre tokens de paquetes de red, no sobre lenguaje natural) |
| Licencia | other |
| Formato de pesos | PyTorch (`best.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

SAGEN combina dos modelos Transformer con un renderizador determinista. El modelo de escenario recibe un JSON de escenario que indica que ataques ocurren y cuando, y produce una agenda de sesiones; en SAGEN-CIC incluye un modelo benigno (`benign_gpt`, el seleccionado) y modelos de ataque definidos en `attacks.json`, con alternativas `benign_tpp`, `benign_tpp256` y `benign_tpp_d0` comparadas en el informe `reports/m2v2_agenda_eval.md`. El modelo de sesion genera los paquetes de cada sesion como tokens sobre un vocabulario especifico (6.191 tokens en CIC; 9.198 en la variante conjunta) y un renderizador determinista escribe el PCAP, los flujos NFStream (`*_flows.csv`) y el ground truth por sesion.

Los datos de entrenamiento son CIC-IDS2017 (red empresarial) y CTU-13 (red de campus), que no se redistribuyen en el repositorio. SAGEN-CIC se entrena solo con CIC-IDS2017; SAGEN-Joint es un fine-tune de SAGEN-CIC sobre CIC-IDS2017 + CTU-13 e incorpora un token de red (enterprise, campus, campus_background) en el modelo de escenario. La ablacion SAGEN-CTU se entrena desde cero solo con CTU-13. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de trafico de red sintetico en formato PCAP a partir de escenarios JSON declarativos.
- Generacion de agendas de sesiones con ataques y trafico benigno controlados por escenario.
- Generacion de flujos etiquetados (NFStream, `*_flows.csv`) y ground truth por sesion.
- Soporte de dos dominios de red: empresarial (CIC-IDS2017) y campus (CTU-13) en la variante Joint.
- Modelado de trafico de fondo (background) en la variante conjunta.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingues en el sentido habitual de un LLM; el modelo no procesa lenguaje natural.
- Requiere GPU NVIDIA para el modelo de sesion.

## Casos de uso

- Aumento de datasets de IDS: generar trafico etiquetado sintetico para equilibrar clases minoritarias de ataque y entrenar o validar detectores sin depender de capturas reales escasas.
- Evaluacion controlada de detectores: construir escenarios con ataques y tasas de trafico benigno conocidas para medir precision y recall de un IDS bajo condiciones reproducibles.
- Pruebas de regresion de pipelines de seguridad: generar PCAPs etiquetados en CI para verificar que un parser o detector procesa correctamente flujos y alertas.
- Simulacion de redes empresariales y de campus: usar SAGEN-Joint con el token de red adecuado para reproducir perfiles de trafico de cada dominio.
- Investigacion en generacion de trafico: comparar SAGEN-CIC, SAGEN-Joint y la ablacion SAGEN-CTU para estudiar el efecto del entrenamiento conjunto y del entrenamiento desde cero.
- Formacion y demos: crear capturas etiquetadas para laboratorios de analisis de trafico sin exponer datos reales de produccion.
- Validacion de renderizadores y formatos: comprobar la coherencia entre agenda, tokens de sesion y PCAP generado mediante el ground truth por sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria para el modelo de sesion (segun la model card).
- VRAM estimada: no disponible; el modelo de sesion de SAGEN-CIC tiene 29,6 M de parametros, lo que sugiere requisitos modestos, pero no se documenta la VRAM exacta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: el flujo documentado es el repositorio de codigo con `uv sync` y el comando `pcapgen-generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de trafico PCAP etiquetado.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- El autor esta anonimizado para revision doble ciego; la disponibilidad y mantenimiento futuros no estan garantizados.
- Los datasets de entrenamiento (CIC-IDS2017 y CTU-13) no se redistribuyen, lo que limita la reproduccion completa.
- El trafico generado es sintetico: puede no capturar todas las variaciones de trafico real y presentar sesgos derivados de los datasets de entrenamiento.
- El modelo no procesa lenguaje natural; no debe evaluarse con benchmarks de LLM (MMLU, HumanEval, GSM8K).
- Requiere GPU NVIDIA para el modelo de sesion y el codigo del repositorio asociado; los pesos por si solos no son suficientes.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni rendimiento medido.
- Los `config.json` de los modelos de sesion registran rutas de datos de entrenamiento solo como referencia; la generacion no las lee.

## Enlaces

- Hugging Face: https://huggingface.co/sagen-anon/SAGEN
- Codigo, pasos de reproduccion y formato de escenario: https://anonymous.4open.science/r/SAGEN/README.md
