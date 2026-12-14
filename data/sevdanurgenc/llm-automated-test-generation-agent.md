# SevdanurGenc/LLM-Automated-Test-Generation-Agent

## Resumen

TestAjanı (publicado en Hugging Face como `SevdanurGenc/LLM-Automated-Test-Generation-Agent`) no es un modelo de lenguaje en sentido estricto, sino un repositorio que aloja el proyecto de un agente de generacion automatica de tests. El autor, SevdanurGenc, presenta una aplicacion completa (backend FastAPI, frontend React, sandbox Docker) que orquesta un LLM local servido mediante Ollama para explicar codigo y generar suites de pruebas unitarias, de contrato e de interfaz web en Python, JavaScript/TypeScript y Java.

El sistema se apoya en un bucle de agente con cuatro fases (planificar, implementar, verificar y reparar) y utiliza tool calling para que el modelo escriba los tests, los ejecute en un sandbox aislado sin red y reciba retroalimentacion real de compiladores y runners. El modelo por defecto es `qwen2.5-coder:7b`, aunque la arquitectura permite conectar cualquier modelo de Ollama con soporte de tool calling, asi como APIs en la nube de OpenAI y Anthropic.

La relevancia del proyecto reside en su enfoque local-first: el codigo fuente no sale de la maquina y la ejecucion de tests se aisla en Docker. Ademas, incorpora evaluacion mediante cobertura de lineas, mutation testing y fallos sembrados manualmente, lo que permite medir la calidad de las suites generadas mas alla de que simplemente compilen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de un agente/orquestador, no un modelo de pesos publicados |
| Parametros totales | No disponible (el modelo por defecto es `qwen2.5-coder:7b`, ~7 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo conectado via Ollama) |
| Tipos de cuantizacion | No disponible (gestionados por Ollama; el modelo por defecto se descarga ~5 GB) |
| Idiomas soportados | Interfaz en turco e ingles; lenguajes de codigo: Python, JavaScript, TypeScript, Java |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo no contiene pesos; el modelo se descarga via Ollama) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni pesos publicados: es un proyecto de software que actua como orquestador de agentes. La arquitectura del agente sigue un bucle Plan → Implement → Verify → Repair, con una fase posterior de evaluacion (mutation testing y fallos sembrados) y una fase opcional de fortalecimiento guiada por mutantes supervivientes. El modelo subyacente es intercambiable: por defecto `qwen2.5-coder:7b` servido en Ollama, y opcionalmente modelos de OpenAI, servidores compatibles (LM Studio, OpenRouter, vLLM) o Anthropic Claude.

Las decisiones de diseno estan orientadas a que modelos locales pequenos funcionen de forma fiable: verificacion obligatoria de los tests por parte del orquestador aunque el modelo no los ejecute, una capa de recuperacion que convierte JSON o bloques de codigo en tool calls, compactacion de contexto en cada iteracion, seleccion de la mejor version verificada y retroalimentacion accionable que incluye el texto fuente de las lineas no cubiertas. Tambien se mide el consumo energetico por ejecucion integrando la potencia de la GPU en Wh. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO, ya que no se entrena ningun modelo en este repositorio.

## Capacidades

- Generacion de tests unitarios para Python (pytest), JavaScript/TypeScript (Jest + Babel) y Java (JUnit 5).
- Generacion de tests de interfaz/contrato (API publica, firmas, tipos de excepcion).
- Generacion de tests de interfaz web con Playwright.
- Explicacion de codigo fuente en los lenguajes soportados.
- Tool calling: `write_tests`, `run_tests`, `read_source`, `report_bug` y `finish`.
- Bucle de auto-reparacion a partir de errores de compilacion, tests fallidos y lineas no cubiertas.
- Fortalecimiento guiado por mutation testing (kill de mutantes supervivientes).
- Deteccion de posibles bugs reales en el codigo bajo prueba mediante `report_bug`.
- Evaluacion con cobertura de lineas (coverage.py, Istanbul, JaCoCo), mutation score (8 familias de operadores) y fallos sembrados.
- Interfaz bilingue turco/ingles con timeline del agente, mapa de cobertura y mutantes sobre el codigo fuente, descarga de tests, evaluacion por lotes e historial.
- Monitor de GPU en tiempo real y seleccion de dispositivo de computo (Auto / GPU / CPU).
- Soporte opcional de modelos en la nube (OpenAI, Anthropic y servidores compatibles).

## Casos de uso

- Generacion de tests unitarios en proyectos Python: el agente recibe el codigo, planifica casos limite y escribe tests con pytest que se ejecutan en el sandbox hasta alcanzar un objetivo de cobertura, lo que resulta util para elevar rapidamente la cobertura en modulos heredados.
- Tests de contrato para APIs publicas: en librerias JavaScript/TypeScript o Java se pueden generar suites que verifiquen firmas, tipos de excepcion y comportamiento de la API publica, ideales para detectar rupturas de compatibilidad antes de un release.
- Pruebas de interfaz web con Playwright: el agente puede generar y validar tests end-to-end de una aplicacion web, ejecutandolos en un sandbox sin red para garantizar reproducibilidad.
- Auditoria de calidad de tests existentes: gracias al mutation testing y a los fallos sembrados, el sistema permite medir si una suite realmente detecta defectos, no solo si pasa.
- Deteccion de bugs en codigo de produccion: la herramienta `report_bug` permite al agente marcar un test fallido como sintoma de un defecto real en el codigo bajo prueba, lo que sirve como senal para revision manual.
- Entornos con requisitos estrictos de privacidad: al ejecutarse integramente en local con Ollama y sin acceso de red durante la ejecucion de tests, es adecuado para codigo propietario que no puede enviarse a APIs externas.
- Integracion en flujos de desarrollo con Docker: los lanzadores multiplataforma (Windows, macOS, Linux) y la API FastAPI permiten incorporar la generacion de tests como paso previo a la integracion continua.
- Evaluacion comparativa de modelos de codigo: la fase de evaluacion por lotes permite comparar distintos modelos (locales o en la nube) sobre el mismo corpus de codigo y medir cobertura y mutation score.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Docker Desktop (o Docker Engine en Linux) es el unico requisito declarado; el sandbox se ejecuta con `--network none` y limites de CPU y memoria.
- El modelo por defecto (`qwen2.5-coder:7b`) se descarga en la primera ejecucion y ocupa aproximadamente 5 GB en disco.
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~7B en cuantizacion de 4 bits se situa tipicamente en el rango de 5-6 GB, aunque el dato no se confirma en la documentacion.
- GPU recomendadas: no disponible. La aplicacion detecta automaticamente si Ollama usa GPU y muestra un monitor con nombre de tarjeta, utilizacion y VRAM usada/total.
- Cabe en GPU de consumo: presumiblemente si para el modelo por defecto de 7B, aunque no se especifica en la informacion disponible.
- Opciones de despliegue: Ollama como backend local; opcionalmente OpenAI, Anthropic, LM Studio, OpenRouter o vLLM como servidores compatibles.
- Latencia y throughput: no disponibles. Se mide el consumo energetico por ejecucion en Wh integrando la potencia de la GPU muestreada cada segundo.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo propio, por lo que la comparacion con modelos de la misma categoria no aplica directamente. Como referencia, el modelo por defecto es `qwen2.5-coder:7b`, y el sistema puede conectarse a otras alternativas de codigo con tool calling, pero no se ofrecen datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni un modelo entrenado; es un proyecto de agente que depende de modelos externos servidos via Ollama o APIs en la nube.
- La licencia no esta indicada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido.
- El rendimiento depende en gran medida del modelo conectado: los modelos locales pequenos pueden requerir las capas de recuperacion y compactacion para funcionar de forma fiable.
- La generacion de tests puede producir suites incompletas o incorrectas si el modelo no sigue las instrucciones de tool calling; el orquestador mitiga esto con verificacion obligatoria, pero no lo elimina.
- La cobertura de lineas y el mutation score no garantizan la ausencia de defectos; los fallos sembrados son un complemento, no una prueba exhaustiva.
- La ejecucion de tests se limita a los lenguajes y frameworks soportados (pytest, Jest, JUnit 5, Playwright); otros lenguajes no estan cubiertos.
- El sandbox ejecuta codigo generado por el modelo; aunque se aisla sin red y con limites de recursos, conviene revisar las suites antes de integrarlas en produccion.
- La documentacion principal esta parcialmente en turco (por ejemplo, `docs/AJAN_MIMARISI.md`), lo que puede dificultar el mantenimiento a equipos no turcohablantes.
- Riesgo de sesgos y alucinaciones inherente al modelo subyacente; no se documentan evaluaciones de sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SevdanurGenc/LLM-Automated-Test-Generation-Agent
- Ollama: https://ollama.com
- Documentacion de arquitectura del agente (turco): docs/AJAN_MIMARISI.md (dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
