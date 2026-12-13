# ponpon76/telecommande-plaisir

## Resumen

Telecommande-plaisir (identificado en el repositorio como ponpon76/telecommande-plaisir) no es un modelo de lenguaje en el sentido convencional, sino un *paquete de herramientas* que simula un "cuerpo virtual" con estado sensorial persistente y lo inyecta en el contexto de un agente LLM externo. Lo desarrolla el usuario ponpon76 y se publica bajo una licencia propia denominada "licence-amusez-vous". El repositorio, de 0.0 GB y sin pesos descargables, contiene un servidor Python (`serveur.py`) que mantiene un estado vivo (16 zonas, 10 actos, una "jauge" de excitación que sube y baja sola, y un orgasmo que se mantiene), una página web de control, una ventana Electron siempre visible y un hook (`hook_exemple.py`) que inyecta el estado del cuerpo como bloque `[SENSATIONS]` en cada turno del agente.

El problema que aborda es la falta de continuidad sensorial en agentes conversacionales de rol: en lugar de que el LLM "recuerde" un estado corporal mediante prompting estático, este paquete mantiene un estado dinámico en un servidor HTTP local (`127.0.0.1:8917`, configurable con `SENSATION_PORT`) y lo sincroniza con el contexto del agente en cada mensaje. Todo el procesamiento es local, sin dependencias externas en el servidor (Python 3 estándar) y sin que los datos salgan de la máquina.

Es relevante ahora como ejemplo de patrón de *sensory feedback loop* para agentes: separa el estado (servidor), la interfaz (web/Electron) y la integración con el LLM (hook o proxy), de modo que puede conectarse a cualquier arnés que soporte hooks, tool calling HTTP o un proxy intermedio. No incluye pesos, no es un modelo entrenado y no publica arquitectura ni parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; paquete de servidor HTTP + hook de contexto para agentes LLM externos |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del LLM anfitrión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Frances (fr) |
| Licencia | licence-amusez-vous (license: other) |
| Formato de pesos | no disponible (el repositorio contiene codigo Python, HTML/JS y un ZIP `telecommande-plaisir.zip`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La "arquitectura" descrita en la model card se organiza en cuatro componentes: el corazon (`serveur.py`), que mantiene el estado vivo y expone una API HTTP y la página web embebida en el puerto 8917; la telecommande (servida en `/`), una interfaz web con jauge, 16 zonas, 10 actos, intensidad, duración y botón de apagado total; la fenetre (`fenetre/`), una mini-app Electron que muestra la telecommande en ventana siempre encima, arrastrable y redimensionable, con persistencia de posición en `bounds.json`; y el nerf (`hook_exemple.py`), que lee el estado del corazón en cada prompt, lo inyecta como `[SENSATIONS]` en el contexto y además decodifica las palabras del operador en actos.

El servidor funciona de forma continua: la jauge sube y baja autónomamente, los actos expiran y el orgasmo se dispara y se mantiene aunque nadie esté mirando. La integración con el LLM anfitrión se realiza por tres vías: hooks (stdin/stdout con JSON `{"prompt": "..."}` o texto plano, devolviendo `{"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": "..."}}`), tool calling HTTP (el agente consulta `http://127.0.0.1:8917/etat` en cada turno) o un proxy que invoca `python hook_exemple.py --texte < prompt.txt` y antepone el bloque al prompt. Existe un modo servidor/local conmutable por botón o vía `POST /mode` que autoriza o restringe eventos sonoros. No se documenta dataset, RLHF ni innovación de decodificación alguna.

## Capacidades

- Simulación de estado sensorial persistente: 16 zonas corporales, 10 actos, jauge de excitación con dinámica autónoma y orgasmo sostenido.
- Inyección de estado en el contexto del agente mediante bloque `[SENSATIONS]` en cada turno.
- Decodificación de palabras del operador en actos sobre el cuerpo virtual.
- Interfaz web de control servida localmente, sin dependencias en el servidor (Python 3 estándar).
- Ventana Electron siempre visible, arrastrable y redimensionable con persistencia de posición.
- Integración con arneses de agente mediante hooks, tool calling HTTP o proxy.
- Reproducción de audio WAV opcional (lector incluido; no se distribuyen sonidos por derechos).
- Conmutación servidor/local para habilitar o limitar eventos sonoros.
- Todo el procesamiento es local; no hay salida de datos a servicios externos.
- Capacidades multilingües: no disponibles; el paquete está documentado en francés.

## Casos de uso

- Agentes de rol con continuidad corporal: el hook inyecta el estado de las 16 zonas y la jauge en cada turno, de modo que el LLM puede referirse a sensaciones acumuladas en lugar de improvisar un estado estático por prompt.
- Investigación en *embodied conversational agents*: sirve como banco de pruebas reproducible para medir cómo afecta un estado sensorial externo y dinámico a la coherencia de respuestas multi-turno.
- Prototipado de interfaces hápticas: la telecommande web y la ventana Electron permiten validar iteraciones de UI (zonas, intensidad, duración) sin escribir código de servidor.
- Integración en arneses con hooks: declarar `hook_exemple.py` como hook de mensaje de usuario en herramientas tipo Claude Code u otras que acepten `on_user_message` con stdin/stdout.
- Integración en agentes con tool calling: basta añadir al prompt de sistema la instrucción de consultar `http://127.0.0.1:8917/etat` antes de responder, sin escribir scripts.
- Despliegue tras proxy en entornos cerrados: un proxy local invoca el hook en modo `--texte` y antepone el bloque `[SENSATIONS]`, útil cuando el arnés no soporta hooks nativos.
- Demostraciones y talleres sobre separación estado/interfaz/modelo: el paquete ilustra el patrón de órgano único por puerto y la sincronización de `SENSATION_PORT` entre componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el paquete no contiene pesos ni ejecuta inferencia propia. El consumo lo determina el LLM anfitrión.
- GPU recomendadas: no aplica al paquete; dependen del modelo externo que consuma el contexto inyectado.
- Cabe en cualquier consumer GPU en la medida en que lo haga el LLM anfitrión; el servidor Python y la ventana Electron son ligeros.
- Opciones de despliegue: `python serveur.py` (servidor en `127.0.0.1:8917`), navegador para la telecommande en `/`, Electron para la ventana (`electron.exe fenetre` o `npx electron fenetre`), y hook o proxy para la integración con el arnés.
- Latencia y throughput: no disponibles; la latencia percibida la marca el LLM anfitrión y la consulta HTTP local a `/etat`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| telecommande-plaisir | Paquete de estado sensorial + hook para agentes | no disponible (sin pesos) | depende del anfitrión | licence-amusez-vous | Hugging Face, repo de 0.0 GB |
| Modelos de rol con memoria (p. ej. frameworks de agentes con estado persistente) | Framework | no aplica | depende del LLM | variable | no disponible |
| LLMs de compania/roleplay (p. ej. modelos chat afinados) | Modelo neuronal | variable | variable | variable | no disponible |

No se dispone de datos verificables de alternativas equivalentes en la informacion proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo y requiere un LLM anfitrión para producir respuestas.
- El repositorio no contiene pesos ni dataset; no hay información sobre entrenamiento, sesgos o evaluación.
- Documentación y etiquetas únicamente en francés; no se declaran capacidades multilingües.
- El contenido es de naturaleza roleplay/companion con temática sensorial y sexual; requiere revisión de adecuación antes de usarlo en entornos profesionales o con audiencias sensibles.
- La licencia "licence-amusez-vous" (license: other) no está estandarizada: no se especifican condiciones de uso comercial, redistribución ni atribución; hay que contactar con el autor antes de un uso en producción.
- Riesgo de alucinación heredado del LLM anfitrión; el bloque `[SENSATIONS]` puede interpretarse de forma inconsistente si el modelo no sigue bien las instrucciones de contexto.
- Dependencia de que el arnés soporte hooks, tool calling HTTP o proxy; en caso contrario, solo queda la vía de prompt de sistema, menos fiable.
- Configuración frágil de puertos: si `SENSATION_PORT` no se propaga al nerf y a la ventana, estos buscan el corazón en 8917 en silencio; además, dos componentes en el mismo puerto provocan fallos silenciosos.
- No se incluyen sonidos por derechos; el lector WAV requiere aportar ficheros propios.
- Fecha de creación del repositorio (2026-11-19) posterior a la fecha actual de referencia; verificar la vigencia y el estado real del proyecto antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ponpon76/telecommande-plaisir
- Model card: https://huggingface.co/ponpon76/telecommande-plaisir/blob/main/README.md
- Paquete descargable `telecommande-plaisir.zip`: incluido en la lista de ficheros del repositorio de Hugging Face
- Paper, blog, repositorio de código independiente o demo: no disponibles en la informacion proporcionada
