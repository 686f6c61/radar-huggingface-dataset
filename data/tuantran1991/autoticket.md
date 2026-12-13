# tuantran1991/autoticket

## Resumen

Autoticket (identificador `tuantran1991/autoticket`) no es un modelo de inteligencia artificial, sino una herramienta de automatizacion de escritorio publicada en Hugging Face. Se trata de una aplicacion Windows escrita en PowerShell con interfaz WPF que automatiza la gestion de tickets de atencion al cliente en el portal interno de Phong Vu, una cadena de distribucion de informatica vietnamita. La herramienta monitoriza la lista de tickets asignados, los acepta automaticamente segun el turno de trabajo, mantiene la sesion iniciada y se actualiza a si misma desde el repositorio de Hugging Face.

El proyecto esta desarrollado por el usuario `tuantran1991` y se distribuye con licencia MIT. El repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y no declara pipeline, idiomas ni arquitectura de modelo. La model card esta redactada integramente en vietnamita y describe funcionalidades operativas (turnos CS/HC/CC, modos Admin y "Trực 1 mình", pausas y horarios fuera de jornada, actualizacion automatica) en lugar de capacidades de inferencia.

Por tanto, esta ficha documenta una utilidad de automatizacion RPA ligera y no un modelo de lenguaje. Cualquier evaluacion de capacidades cognitivas, benchmarks o requisitos de VRAM carece de sentido en este caso, y se indica explicitamente como no disponible en cada apartado correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; herramienta RPA de escritorio en PowerShell + WPF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta en vietnamita) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene scripts `.ps1`, `.xaml`, `.js` y binarios `.dll`/`.exe`) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene pesos ni proceso de entrenamiento. La "arquitectura" del proyecto es una aplicacion de escritorio compuesta por un script principal `Autoticket.ps1`, una interfaz WPF definida en `Autoticket.xaml`, un panel JavaScript inyectado en el popup de ticket (`WorkHelperPanel.js`), un actualizador `Update-Autoticket.ps1` y dependencias de automatizacion de navegador basadas en Selenium (`WebDriver.dll` y `msedgedriver.exe`). La herramienta controla Microsoft Edge mediante WebDriver y reutiliza un perfil de navegador persistente (`EdgeProfile\`) para conservar la sesion autenticada en `cc.phongvu.vn`.

El mecanismo de actualizacion descarga los cuatro archivos principales desde el repositorio de Hugging Face y conserva los cambios locales detectados respecto a la ultima sincronizacion, usando un archivo de estado `.autoticket-update.json`. No hay dataset, tokens de entrenamiento, RLHF ni innovacion de inferencia que documentar.

## Capacidades

- Aceptacion automatica de tickets asignados segun el turno configurado (CS, HC o CC).
- Dos modos operativos: reparto por parte del administrador o atencion en solitario ("Trực 1 mình").
- Limite configurable de tickets maximos y de tickets aceptados por cada ciclo de escaneo.
- Pausa automatica durante descansos y fuera de horario, con reanudacion programada.
- Opcion de seguir aceptando tickets pendientes durante periodos marcados como no disponibles.
- Cambio automatico a modo en solitario despues de las 16:30 si el administrador tarda en repartir.
- Interfaz WPF con cabecera Phong Vu, indicador ONLINE/OFFLINE, estadisticas de tickets, registro de actividad y reloj flotante con KPI.
- Boton de reinicio interno que cierra y relanza la herramienta sin intervencion manual.
- Autoactualizacion desde Hugging Face al ejecutar `Chay.bat`.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni agentes. La funcion de creacion de tickets se ha separado en una herramienta independiente llamada `TạoPhiếu`.

## Casos de uso

- Atencion al cliente en turnos de alta demanda: la herramienta acepta automaticamente los tickets entrantes del turno activo, reduciendo el tiempo de primera respuesta en colas con SLA estricto.
- Operacion de centralita con reparto manual: en modo Admin, el agente solo recibe los tickets que el supervisor le asigna, evitando que la cola se desborde hacia operadores ocupados.
- Cobertura en solitario de franjas horarias: el modo "Trực 1 mình" permite que un unico operador absorba toda la cola cuando no hay companeros disponibles.
- Gestion de pausas y horarios: la herramienta suspende la aceptacion durante descansos y fuera de jornada, y se reanuda sola, lo que evita tickets aceptados sin atencion inmediata.
- Continuidad de sesion en equipos compartidos: el perfil de Edge persistente mantiene la autenticacion entre reinicios, util en puestos con varios operadores por maquina.
- Despliegue y mantenimiento centralizado: el actualizador descarga nuevas versiones desde Hugging Face y respeta las modificaciones locales, lo que simplifica la distribucion en flotas de puestos de atencion.
- Control de carga por operador: los limites de tickets maximos y por ciclo permiten ajustar la carga segun la capacidad real de cada agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de rendimiento, latencia ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se ejecuta ningun modelo neuronal.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Sistema operativo: Windows, con Microsoft Edge instalado y `msedgedriver.exe` alineado con la version del navegador.
- Dependencias: PowerShell, .NET/WPF, Selenium WebDriver (`WebDriver.dll`) y un directorio unico para todos los archivos del programa (por ejemplo `C:\Autoticket`).
- Opciones de despliegue: ejecucion local mediante `Chay.bat`, que comprueba actualizaciones y relanza la herramienta. No soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autoticket (`tuantran1991/autoticket`) | RPA de escritorio para tickets | no disponible | no disponible | MIT | Hugging Face, 0 descargas |
| Herramienta `TạoPhiếu` (mismo autor) | Utilidad separada de creacion de tickets | no disponible | no disponible | no disponible | Referenciada en la model card, sin enlace directo |
| Alternativas de RPA generico (UiPath, Power Automate) | Plataformas comerciales de automatizacion | no disponible | no disponible | Propietaria | Comercial |

No se identifican en la informacion proporcionada otros modelos o herramientas directamente comparables en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa lenguaje natural y no dispone de capacidades cognitivas evaluables.
- Dependencia total de la interfaz web de `cc.phongvu.vn`: cualquier cambio en el portal puede romper la automatizacion.
- Requiere mantener actualizado `msedgedriver.exe` en sincronia con la version de Microsoft Edge instalada.
- El almacenamiento de contrasenas en `config_v2.xml` usa DPAPI de Windows cuando esta disponible; en caso contrario recurre a Base64, que no es cifrado real y permite decodificar la credencial trivialmente.
- Riesgo de exposicion de credenciales si se suben `config_v2.xml`, `EdgeProfile\` o `.autoticket-update.json` al repositorio; la model card advierte explicitamente de no hacerlo.
- La documentacion esta unicamente en vietnamita, lo que limita su adopcion por equipos no vietnamitas.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni de mantenimiento por parte de terceros.
- La licencia MIT permite uso comercial, pero la herramienta esta disenada para un portal corporativo concreto y su uso fuera de ese contexto carece de soporte.
- No se especifican sesgos, tasas de alucinacion ni limitaciones de contexto e idioma porque no aplican a esta clase de software.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tuantran1991/autoticket
- Portal objetivo de la automatizacion: https://cc.phongvu.vn
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
